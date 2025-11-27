from .mock_subsystem import MockSubsystem

class SubsystemRepository:
    def __init__(self):
        self._subs = {}
        self.register(MockSubsystem())

    def register(self, subsystem):
        self._subs[subsystem.name] = subsystem

    def get(self, name):
        return self._subs.get(name)

    def list(self):
        return list(self._subs.keys())

