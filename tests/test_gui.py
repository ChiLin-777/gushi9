"""GUI测试模块 - 测试图形界面功能"""
import unittest
import sys
from unittest.mock import Mock, patch

sys.path.insert(0, 'src')


class TestGUIModules(unittest.TestCase):
    """测试GUI模块的导入和基本功能"""
    
    def test_gui_import(self):
        """测试GUI模块导入"""
        from src.gui import MainWindow, PracticeFrame, ResultFrame, SettingsFrame
        self.assertTrue(hasattr(MainWindow, 'run'))
        self.assertTrue(hasattr(PracticeFrame, '_create_widgets'))
        self.assertTrue(hasattr(ResultFrame, '_load_history'))
        self.assertTrue(hasattr(SettingsFrame, '_save_settings'))
    
    def test_observer_pattern(self):
        """测试观察者模式实现"""
        from src.gui.observer import Subject, PracticeState
        
        subject = Subject()
        observer_mock = Mock()
        
        subject.attach(observer_mock)
        subject.notify("test_data")
        
        observer_mock.assert_called_once_with("test_data")
        
        subject.detach(observer_mock)
        subject.notify("another_data")
        
        observer_mock.assert_called_once()
    
    def test_practice_state(self):
        """测试练习状态管理"""
        from src.gui.observer import PracticeState
        
        state = PracticeState()
        observer_mock = Mock()
        state.attach(observer_mock)
        
        state.start_practice()
        self.assertEqual(state.state, PracticeState.STATE_PRACTICING)
        
        state.record_answer(True)
        self.assertEqual(state._correct_count, 1)
        
        state.record_answer(False)
        self.assertEqual(state._wrong_count, 1)
        
        state.finish_practice()
        self.assertEqual(state.state, PracticeState.STATE_FINISHED)
    
    def test_main_window_structure(self):
        """测试主窗口结构"""
        from src.gui.main_window import MainWindow
        
        with patch('tkinter.Tk'):
            app = MainWindow()
            self.assertEqual(app.VERSION, "2.0.0")
            self.assertTrue(hasattr(app, '_data_manager'))
            self.assertTrue(hasattr(app, '_practice_state'))


if __name__ == '__main__':
    unittest.main()