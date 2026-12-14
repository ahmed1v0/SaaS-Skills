"""Deliberately defective synthetic business workflows; never use as production code."""


def receive(order, stock, receipts, receipt_id, tenant, quantity):
    key = (tenant, order['sku'])
    stock[key] = stock.get(key, 0) + quantity
    order['received'] += quantity
    receipts[receipt_id] = (tenant, order['id'], quantity)
    return quantity


def apply_event(payments, events, event, verified):
    payment = payments[event['payment_id']]
    payment['status'] = event['status']
    events[event['id']] = (event['tenant'], event['payment_id'], event['amount'], event['status'])
    return payment['status']


def export_rows(rows, memberships, actor, tenant, start, end):
    return [row['id'] for row in rows if start <= row['time'] <= end]


def accept_invite(invites, memberships, token, account, now):
    invite = invites[token]
    memberships[(invite['tenant'], account)] = invite['role']
    invite['used'] = True
    return invite['tenant']
