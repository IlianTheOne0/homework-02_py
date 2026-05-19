class Db:
    def __init__(self):
        self._tables = {}

    def CreateTable(self, name, table):
        self._tables[name] = table

    def GetTable(self, name):
        return self._tables.get(name)

class Table:
    def __init__(self, _headers = None):
        self._headers = _headers if _headers is not None else []
        self._instance = {}

    def Insert(self, value):
        if not isinstance(value, dict):
            raise ValueError("Data must be in {id: tuple} format")
        self._instance.update(value)
        return True

    def Remove(self, key):
        if key in self._instance:
            del self._instance[key]
            return True
        return False

    def List(self):
        return self._instance

    def GetHeaders(self):
        return self._headers