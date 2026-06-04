"""观察者模式实现 - 用于GUI状态通知"""
from typing import Callable, Any


class Subject:
    """主题类 - 管理观察者列表并通知状态变化"""
    
    def __init__(self):
        self._observers = []
    
    def attach(self, observer: Callable[[Any], None]) -> None:
        """添加观察者"""
        if observer not in self._observers:
            self._observers.append(observer)
    
    def detach(self, observer: Callable[[Any], None]) -> None:
        """移除观察者"""
        self._observers.remove(observer)
    
    def notify(self, data: Any = None) -> None:
        """通知所有观察者状态变化"""
        for observer in self._observers:
            observer(data)


class PracticeState(Subject):
    """练习状态管理 - 使用观察者模式通知状态变化"""
    
    STATE_READY = "ready"
    STATE_PRACTICING = "practicing"
    STATE_FINISHED = "finished"
    
    def __init__(self):
        super().__init__()
        self._current_state = self.STATE_READY
        self._question_index = 0
        self._correct_count = 0
        self._wrong_count = 0
        self._start_time = None
    
    @property
    def state(self):
        return self._current_state
    
    @state.setter
    def state(self, new_state: str):
        self._current_state = new_state
        self.notify({"state": new_state})
    
    def start_practice(self):
        """开始练习"""
        self._question_index = 0
        self._correct_count = 0
        self._wrong_count = 0
        self._start_time = None
        self.state = self.STATE_PRACTICING
    
    def record_answer(self, is_correct: bool):
        """记录答题结果"""
        if is_correct:
            self._correct_count += 1
        else:
            self._wrong_count += 1
        self.notify({
            "action": "answer",
            "correct": self._correct_count,
            "wrong": self._wrong_count,
            "is_correct": is_correct
        })
    
    def finish_practice(self):
        """完成练习"""
        self.state = self.STATE_FINISHED
        self.notify({
            "action": "finish",
            "correct": self._correct_count,
            "wrong": self._wrong_count,
            "total": self._correct_count + self._wrong_count
        })