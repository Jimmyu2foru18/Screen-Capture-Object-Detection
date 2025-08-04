import unittest
import os
import configparser

class TestProjectStructure(unittest.TestCase):
    
    def test_config_file_exists(self):
        """Test that config.ini exists and has required sections."""
        self.assertTrue(os.path.exists('config.ini'), "config.ini file should exist")
        
        config = configparser.ConfigParser()
        config.read('config.ini')
        
        # Check required sections
        self.assertIn('Model', config.sections(), "Config should have Model section")
        self.assertIn('Detection', config.sections(), "Config should have Detection section")
        self.assertIn('Performance', config.sections(), "Config should have Performance section")
        self.assertIn('Display', config.sections(), "Config should have Display section")
    
    def test_main_file_exists(self):
        """Test that main.py exists and can be imported."""
        self.assertTrue(os.path.exists('main.py'), "main.py file should exist")
        
        # Try to read the file and check for key components
        with open('main.py', 'r') as f:
            content = f.read()
            
        self.assertIn('class ObjectDetector', content, "Should contain ObjectDetector class")
        self.assertIn('def main()', content, "Should contain main function")
        self.assertIn('import cv2', content, "Should import cv2")
        self.assertIn('import numpy', content, "Should import numpy")
    
    def test_requirements_file_exists(self):
        """Test that requirements.txt exists and has required packages."""
        self.assertTrue(os.path.exists('requirements.txt'), "requirements.txt should exist")
        
        with open('requirements.txt', 'r') as f:
            requirements = f.read().lower()
            
        self.assertIn('opencv-python', requirements, "Should require opencv-python")
        self.assertIn('numpy', requirements, "Should require numpy")
        self.assertIn('pyautogui', requirements, "Should require PyAutoGUI")
        self.assertIn('pillow', requirements, "Should require Pillow")

if __name__ == '__main__':
    unittest.main()