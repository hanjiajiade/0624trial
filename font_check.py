# -*- coding: utf-8 -*-
"""font_check.py —— 字体可用性检查与自动回退

用法：
    from font_check import FontResolver
    fr = FontResolver()
    title_font = fr.pick('思源宋体', ['方正粗雅宋', '华文中宋', '宋体'])
    # title_font 一定是本机真实可用的字体名
"""

import os
import sys
import winreg

# Windows 注册表里字体名是中文，但 System.Drawing 返回的可能是英文名；
# 这里维护一个「中文名 → 英文名」的等价表，匹配时双向尝试。
_ALIAS = {
    '微软雅黑': 'Microsoft YaHei',
    '黑体':     'SimHei',
    '宋体':     'SimSun',
    '楷体':     'KaiTi',
    '等线':     'DengXian',
    '华文中宋': 'STZhongsong',
    '华文宋体': 'STSong',
    '华文黑体': 'STHeiti',
    '思源宋体': 'Source Han Serif SC',
    '思源黑体': 'Source Han Sans SC',
}


class FontResolver:
    """读取注册表字体列表，按候选顺序返回第一个可用字体。"""

    def __init__(self):
        self._installed = self._load_installed_fonts()

    def _load_installed_fonts(self):
        """从 HKLM 字体注册表读取所有已安装字体的显示名（含中英文）。"""
        names = set()
        for sub in (r'SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts',
                    r'SOFTWARE\WOW6432Node\Microsoft\Windows NT\CurrentVersion\Fonts'):
            try:
                key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, sub)
            except OSError:
                continue
            try:
                i = 0
                while True:
                    try:
                        value_name, _, _ = winreg.EnumValue(key, i)
                        # 注册表 value 形如 "Microsoft YaHei Regular (TrueType)" 或 "宋体 & 新宋体 (TrueType)"
                        # 去掉后缀括注
                        clean = value_name.split('(')[0].strip()
                        names.add(clean)
                        # 拆分 & 连接的合并项，如 "宋体 & 新宋体"
                        for part in clean.split('&'):
                            part = part.strip()
                            if part:
                                names.add(part)
                        # 同时把末尾的 Regular/Bold 等样式词去掉再加一份
                        for suffix in (' Regular', ' Bold', ' Light', ' Medium',
                                       ' Semibold', ' SemiBold', ' Black', ' Thin',
                                       ' ExtraLight', ' ExtraBold', ' Heavy'):
                            if clean.endswith(suffix):
                                base = clean[:-len(suffix)].strip()
                                names.add(base)
                                for part in base.split('&'):
                                    part = part.strip()
                                    if part:
                                        names.add(part)
                    except OSError:
                        break
                    i += 1
            finally:
                winreg.CloseKey(key)
        return names

    def available(self, name):
        """字体是否可用（同时尝试中英文别名）。"""
        if name in self._installed:
            return True
        # 试别名
        for k, v in _ALIAS.items():
            if name == k and v in self._installed:
                return True
            if name == v and k in self._installed:
                return True
        return False

    def pick(self, *candidates):
        """按优先级返回第一个可用字体；都不可用则返回最后一个候选（让系统兜底）。"""
        for c in candidates:
            if self.available(c):
                return c
        return candidates[-1] if candidates else 'Microsoft YaHei'

    def report(self, *candidates):
        """调试用：打印每个候选的命中情况。"""
        lines = []
        for c in candidates:
            lines.append(f'{"OK  " if self.available(c) else "MISS"}  {c}')
        return '\n'.join(lines)


if __name__ == '__main__':
    fr = FontResolver()
    print('--- installed font count:', len(fr._installed))
    print(fr.report(
        '思源宋体', '方正粗雅宋', '华文中宋', '宋体',
        '思源黑体', '微软雅黑', '等线', 'DengXian',
        'Impact', 'Arial Black', 'Bahnschrift',
        'Times New Roman', 'Georgia',
    ))
