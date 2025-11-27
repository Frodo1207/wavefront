from flask import request
from service.diagnosis_service import DiagnosisService

service = DiagnosisService()

def register_routes(bp):
    @bp.get('/ping')
    def ping():
        return {'status': 'ok'}

    @bp.get('/compare')
    def compare():
        date1 = request.args.get('date1')
        date2 = request.args.get('date2')
        subsystem = 'mock'
        if not date1 or not date2:
            return {'error': 'missing_params'}, 400
        result = service.compare(subsystem, date1, date2)
        if 'error' in result:
            return result, 404
        return result

    @bp.get('/dates')
    def dates():
        return {'dates': service.list_dates()}
