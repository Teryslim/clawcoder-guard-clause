def pay_amount(employee):
    # Guard clauses: handle exceptional payroll states up front,
    # then fall through to the ordinary case without nesting.
    if employee.is_separated:
        return {"amount": 0, "reason_code": "SEP"}
    if employee.is_retired:
        return {"amount": 0, "reason_code": "RET"}

    # ordinary payroll branch
    return {"amount": employee.normal_pay_amount(), "reason_code": "OK"}
