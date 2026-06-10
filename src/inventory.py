import math

def calculate_eoq(demand,order_cost,holding_cost):

    eoq = math.sqrt(
        (2*demand*order_cost)/holding_cost
    )

    return round(eoq,2)