def pay_amount(employee):
    if employee.is_separated:
        result = {"amount": 0, "reason_code": "SEP"}
    else:
        if employee.is_retired:
            result = {"amount": 0, "reason_code": "RET"}
        else:
            # ordinary payroll branch
            result = {"amount": employee.normal_pay_amount(), "reason_code": "OK"}
    return result
