from data.repository import SubsystemRepository

class DiagnosisService:
    def __init__(self, repo=None):
        self.repo = repo or SubsystemRepository()

    def compare(self, subsystem_name, date1, date2):
        subsystem = self.repo.get(subsystem_name)
        if not subsystem:
            return {'error': 'subsystem_not_found'}

        mc1 = subsystem.get_machine_constants(date1)
        mc2 = subsystem.get_machine_constants(date2)
        kd1 = subsystem.get_key_data(date1)
        kd2 = subsystem.get_key_data(date2)
        lg1 = subsystem.get_logs(date1)
        lg2 = subsystem.get_logs(date2)

        return {
            'subsystem': subsystem_name,
            'date1': date1,
            'date2': date2,
            'differences': {
                'machine_constants_tree': self._diff_tree(mc1, mc2),
                'key_data_changes': self._diff_dict(kd1, kd2),
                'logs_changes': self._diff_logs(lg1, lg2),
            },
        }

    def _diff_dict(self, d1, d2):
        keys = set(d1.keys()) | set(d2.keys())
        changes = []
        for k in keys:
            v1 = d1.get(k)
            v2 = d2.get(k)
            if v1 != v2:
                delta = None
                if isinstance(v1, (int, float)) and isinstance(v2, (int, float)):
                    delta = round(v2 - v1, 3)
                changes.append({'key': k, 'value1': v1, 'value2': v2, 'delta': delta})
        changes.sort(key=lambda x: x['key'])
        return changes

    def _diff_logs(self, l1, l2):
        s1 = set(l1)
        s2 = set(l2)
        return {
            'only_in_1': sorted(list(s1 - s2)),
            'only_in_2': sorted(list(s2 - s1)),
        }

    def _diff_tree(self, t1, t2):
        keys = set(t1.keys()) | set(t2.keys())
        nodes = []
        for k in sorted(keys):
            v1 = t1.get(k)
            v2 = t2.get(k)
            is_dict1 = isinstance(v1, dict)
            is_dict2 = isinstance(v2, dict)
            if is_dict1 or is_dict2:
                c1 = v1 if isinstance(v1, dict) else {}
                c2 = v2 if isinstance(v2, dict) else {}
                children = self._diff_tree(c1, c2)
                if children:
                    nodes.append({'key': k, 'children': children})
            else:
                if v1 != v2:
                    delta = None
                    if isinstance(v1, (int, float)) and isinstance(v2, (int, float)):
                        delta = round(v2 - v1, 3)
                    nodes.append({'key': k, 'value1': v1, 'value2': v2, 'delta': delta})
        return nodes

    def list_dates(self, days=14):
        from datetime import date, timedelta
        today = date.today()
        items = []
        for i in range(days):
            d = today - timedelta(days=i)
            items.append(d.strftime('%Y-%m-%d'))
        return sorted(items)
