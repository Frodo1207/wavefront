from datetime import datetime

class MockSubsystem:
    name = 'mock'

    def _day(self, date_str):
        return datetime.strptime(date_str, '%Y-%m-%d').day

    def get_machine_constants(self, date_str):
        day = self._day(date_str)
        base = 100
        return {
            'optics': {
                'focus_offset': round(base + day * 0.1, 3),
                'tilt_angle_mrad': round((day % 10) * 0.05, 3)
            },
            'alignment': {
                'threshold': round(0.5 + (day % 5) * 0.02, 3),
                'fov_mm': round(25 + (day % 4) * 0.5, 2)
            },
            'stage': {
                'x_gain': round(1.0 + (day % 7) * 0.01, 3),
                'y_gain': round(1.0 + (day % 6) * 0.01, 3)
            }
        }

    def get_key_data(self, date_str):
        day = self._day(date_str)
        return {
            'wafer_yield_rate': round(95.0 - (day % 3) * 0.4, 2),
            'overlay_error_nm': round(2.5 + (day % 4) * 0.2, 2),
            'focus_drift_nm': round((day % 6) * 0.3, 2),
        }

    def get_logs(self, date_str):
        day = self._day(date_str)
        entries = []
        if day % 2 == 0:
            entries += [
                'INFO Calibration completed',
                'WARN Overlay exceed threshold at slot 12',
            ]
        else:
            entries += [
                'INFO Calibration completed',
                'ERROR Stage vibration detected',
            ]
        if day % 3 == 0:
            entries.append('WARN Focus drift trend rising')
        return entries
