class MenuFunctions:
    def __init__(self, Db):
        self.db = Db
        self.id = 0

    def getAllFunctionsNames(self):
        result = ""
        self.id = 0

        for func in dir(self):
            if func[0].isupper():
                self.id += 1
                result += f"{self.id}. {func.replace('_', ' ')}\n"

        return self.id, result

    def execute(self, funcId: int):
        functions = []
        for func in dir(self):
            if func[0].isupper():
                functions.append(func)

        if 0 < funcId <= len(functions): return getattr(self, functions[funcId - 1])()
        else: raise ValueError("Invalid function ID")

    def boolean_to_text(self, value):
        if type(value) == bool: return "Yes" if value else "No"
        return value

    def list_by_columns(self, data):
        table = self.db.GetTable("Recordings")
        headers = table.GetHeaders()

        records = list(data.values())
        result = ""
        col_width = 32

        for start in range(0, len(records), 2):
            chunk = records[start:start + 2]

            for header_index, header in enumerate(headers):
                row = f"{header:<15}"

                for record in chunk:
                    value = str(self.boolean_to_text(record[header_index])) if header_index < len(record) else "<missing>"

                    if len(value) > col_width - 2:
                        value = value[:28] + "..."

                    row += f"{value:<{col_width}}"

                result += row.rstrip() + "\n"

            result += "-" * 80 + "\n\n"

        return result

    def filter(self, condition):
        data = self.db.GetTable("Recordings").List()

        for key, record in data.items():
            if condition(record):
                yield key, record

    def List_every_habit_and_task(self):
        result = "List every habit and task:\n\n"

        table = self.db.GetTable("Recordings")
        result += self.list_by_columns(table.List())

        return False, result

    def Find_task_by_id(self):
        try: task_id = int(input("Find Task by ID:\nEnter the id of the task to find: "))
        except ValueError: return False, "Invalid ID. Please enter a number"

        data = self.db.GetTable("Recordings").List()

        for key, record in data.items():
            if not record:
                continue

            if len(record) > 0 and str(record[0]) == str(task_id):
                return False, self.list_by_columns({key: record})

        return False, "Record not found"

    def Show_records_by_category(self):
        category = input("Enter category: ").strip().lower()

        filtered = dict(self.filter(lambda condition: condition[2].lower() == category))

        return False, "Records by category:\n\n" + self.list_by_columns(filtered)

    def Show_only_completed_records(self):
        filtered = dict(self.filter(lambda condition: condition[4] is True))

        return False, "Completed records:\n\n" + self.list_by_columns(filtered)

    def Show_only_uncompleted_records(self):
        filtered = dict(self.filter(lambda condition: condition[4] is False))

        return False, "Uncompleted records:\n\n" + self.list_by_columns(filtered)

    def Show_records_by_priority(self):
        priority = input("Enter priority (Low, Medium, High): ").strip().lower()

        filtered = dict(self.filter(lambda condition: condition[3].lower() == priority))

        return False, "Records by priority:\n\n" + self.list_by_columns(filtered)

    def Show_records_with_streak_greater_than(self):
        try: min_streak = int(input("Enter minimum streak: "))
        except ValueError: return False, "Invalid number"

        filtered = dict(self.filter(lambda condition: condition[5] > min_streak))

        return False, "Records with streak greater than specified:\n\n" + self.list_by_columns(filtered)

    def Sort_records_by_day_streak(self):
        data = self.db.GetTable("Recordings").List()

        sorted_data = dict(sorted(data.items(), key=lambda pair: pair[1][5], reverse=True))

        return False, "Records sorted by day streak:\n\n" + self.list_by_columns(sorted_data)

    def Sort_records_by_priority(self):
        data = self.db.GetTable("Recordings").List()
        priority_map = {"High": 3, "Medium": 2, "Low": 1}

        sorted_data = dict(sorted(data.items(), key=lambda pair: priority_map.get(pair[1][3], 0), reverse=True))

        return False, "Records sorted by priority:\n\n" + self.list_by_columns(sorted_data)

    def Count_completed_and_uncompleted(self):
        completed = sum(1 for _ in self.filter(lambda record: record[4] is True))
        uncompleted = sum(1 for _ in self.filter(lambda record: record[4] is False))
        
        return False, f"Completed: {completed}\nUncompleted: {uncompleted}"

    def Count_records_in_each_category(self):
        counts = {}
        
        for _, record in self.db.GetTable("Recordings").List().items():
            counts[record[2]] = counts.get(record[2], 0) + 1

        res = "Count by categories:\n"
        for category, amount in counts.items():
            res += f"- {category}: {amount}\n"
            
        return False, res

    def Find_habit_with_longest_streak(self):
        data = self.db.GetTable("Recordings").List()
        if not data: return False, "No records found"

        best = max(data.values(), key=lambda record: record[5])

        return False, f"Longest streak:\n\n" + self.list_by_columns({best[0]: best})

    def Add_new_record(self):
        try: id_value = int(input("Enter ID: "))
        except ValueError: return False, "ID must be a number"

        data = self.db.GetTable("Recordings").List()
        if id_value in data: return False, "ID already exists"

        name = input("Enter name: ").strip()
        if not name: return False, "Name cannot be empty"

        category = input("Enter category: ").strip()

        priority = input("Enter priority (Low, Medium, High): ").strip().capitalize()
        if priority not in ["Low", "Medium", "High"]: return False, "Priority must be Low, Medium, or High"

        try: streak = int(input("Enter day streak: "))
        except ValueError: return False, "Streak must be a number"

        new_record = (id_value, name, category, priority, False, streak)
        self.db.GetTable("Recordings").Insert({id_value: new_record})

        return False, f"Record '{name}' added successfully"

    def Toggle_completion_status(self):
        try: task_id = int(input("Enter record ID: "))
        except ValueError: return False, "ID must be a number"

        data = self.db.GetTable("Recordings").List()
        if task_id in data:
            record = data[task_id]
            new_record = (record[0], record[1], record[2], record[3], not record[4], record[5])

            self.db.GetTable("Recordings").Insert({task_id: new_record})

            status = "Completed" if new_record[4] else "Uncompleted"
            return False, f"Status updated to: {status}"

        return False, "Record not found"

    def Delete_record(self):
        try: task_id = int(input("Enter ID to delete: "))
        except ValueError: return False, "ID must be a number"

        if self.db.GetTable("Recordings").Remove(task_id): return False, "Record deleted successfully"

        return False, "Record not found"

    def Exit(self):
        return True, "Exiting program"