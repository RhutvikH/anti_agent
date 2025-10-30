# tests.py

import unittest
import re
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

class TestGetFiles(unittest.TestCase):
    def setUp(self):
        pass
    
    def match_pattern_correct(self, lines):
        pattern = re.compile(r"^(\s*-.+:\s*file_size=\d+ bytes,\s+is_dir=\w+\s*)*$")
        return bool(re.fullmatch(pattern, lines))

    def match_pattern_error(self, lines):
        pattern = re.compile(r"^\s+Error: .+$")
        return bool(re.fullmatch(pattern, lines))
        
    def test_curDirectory(self):
        result = get_files_info("calculator", ".")
        print(result)
        lines = result.splitlines()
        
        self.assertEqual(lines[0], "Result for current directory:", "Current directory test failed!")
        self.assertTrue(self.match_pattern_correct("\n".join(lines[1:])), "Lines are in invalid format!")

    def test_pkg(self):
        result = get_files_info("calculator", "pkg")
        print(result)
        lines = result.splitlines()
        
        self.assertEqual(lines[0], "Result for 'pkg' directory:", "pkg test failed!")
        self.assertTrue(self.match_pattern_correct("\n".join(lines[1:])), "Lines are in invalid format!")

    def test_bin(self):
        result = get_files_info("calculator", "/bin")
        print(result)
        lines = result.splitlines()
        
        self.assertEqual(lines[0], "Result for '/bin' directory:", "bin test failed!")
        self.assertTrue(self.match_pattern_error("\n".join(lines[1:])), "Lines are in invalid format!")

    def test_parentDir(self):
        result = get_files_info("calculator", "../")
        print(result)
        lines = result.splitlines()
        
        self.assertEqual(lines[0], "Result for '../' directory:", "parent dir test failed!")
        self.assertTrue(self.match_pattern_error("\n".join(lines[1:])), "Lines are in invalid format!")


class TestGetFileContent(unittest.TestCase):
    def setUp(self):
        pass
        
    def test_lorem(self):
        result = get_file_content("calculator", "lorem.txt")
        print(result)
        
    def test_main(self):
        result = get_file_content("calculator", "main.py")
        print(result)        

    def test_pkg(self):
        result = get_file_content("calculator", "pkg/calculator.py")
        print(result)

    def test_bin(self):
        result = get_file_content("calculator", "/bin/cat")
        print(result)

    def test_dne(self):
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        print(result)

 
class TestWriteFileContent(unittest.TestCase):
    def setUp(self):
        pass
        
    def test_lorem(self):
        result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        print(result)
        
    def test_more_lorem(self):
        result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        print(result)        

    def test_not_allowed(self):
        result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        print(result)

class TestRunFile(unittest.TestCase):
    def setUp(self):
        pass
        
    def test_calc_help(self):
        result = run_python_file("calculator", "main.py")
        print(result)
        
    def test_calc_use(self):
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(result)        

    def test_calc_test(self):
        result = run_python_file("calculator", "tests.py")
        print(result)

    def test_parent_dir(self):
        result = run_python_file("calculator", "../main.py")
        print(result)

    def test_non_existent(self):
        result = run_python_file("calculator", "nonexistent.py")
        print(result)

    def test_not_py_file(self):
        result = run_python_file("calculator", "lorem.txt")
        print(result)


if __name__ == "__main__":
    suite = unittest.TestSuite()
    
    # suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestGetFiles))
    # suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestGetFileContent))
    # suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestWriteFileContent))
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestRunFile))
    
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)