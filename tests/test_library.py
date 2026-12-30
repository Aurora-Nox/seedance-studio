import json
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1]/'seedance-studio/scripts/library.py'


class LibraryTest(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        self.group = self.root/'seedance/镜头练习'
        self.group.mkdir(parents=True)
        self.page = self.root/'00-制作导航.html'
        self.note = self.group/'灯塔 [1].md'
        self.note.write_text('BV0000000000\n## 音频转录文字\n### 夜色\n灯塔窗外有光\n### 动作\n放下提灯 </script>\n## 弹幕内容\n弹幕标记', encoding='utf-8-sig')

    def cli(self, *args, ok=True):
        r = subprocess.run([sys.executable,'-X','utf8',str(SCRIPT),'--root',str(self.root),*args],
                           capture_output=True,encoding='utf-8')
        self.assertEqual(r.returncode == 0,ok,r.stderr)
        return r.stdout

    def test_search(self):
        self.assertIn('提灯',self.cli('灯塔','动作','--part','2','--group','镜头'))
        self.assertIn('匹配 0',self.cli('弹幕标记'))
        self.assertFalse(self.page.exists())

    def test_assets(self):
        (self.root/'灯塔 [1].txt').write_text('note',encoding='utf-8')
        self.assertIn('灯塔 [1].txt',self.cli('--assets','灯塔'))

    def test_build(self):
        (self.group/'副本.md').write_text('BV0000000000\n## 音频转录文字\n光', encoding='utf-8')
        self.cli('--build')
        self.cli('--build')
        html = self.page.read_text(encoding='utf-8')
        self.assertNotIn('弹幕标记',html)
        self.assertNotIn('提灯 </script>',html)
        data = json.loads(re.search(r'id="catalog">(.*?)</script>',html).group(1))
        self.assertEqual(len(data['docs']),1)
        self.assertEqual(len(data['docs'][0]['paths']),2)
        self.assertIn('提灯',data['docs'][0]['parts'][1][1])

    def test_preserves_other_page(self):
        self.page.write_text('保留原文件',encoding='utf-8')
        self.cli('--build',ok=False)
        self.assertEqual(self.page.read_text(encoding='utf-8'),'保留原文件')

if __name__ == '__main__':
    unittest.main()
