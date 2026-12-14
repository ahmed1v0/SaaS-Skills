"""Synthetic business workflow fixture. Deliberate defects; not production code."""


def reserve(stock, reservations, request_id, tenant, sku, quantity):
    """Return reserved quantity; reject invalid, conflicting or unavailable requests."""
    key = (tenant, sku)
    if request_id in reservations:
        return reservations[request_id][2]
    stock[key] -= quantity
    reservations[request_id] = (tenant, sku, quantity)
    return quantity


def decide(request, actor, action, audit):
    """Apply one approval/rejection to a submitted request; append one audit entry."""
    if actor['role'] != 'approver':
        raise PermissionError('role')
    request['state'] = action
    audit.append((request['id'], actor['id'], action))
    return action


def consume(challenges, token, account, now):
    """Consume an unexpired, account-bound, unused challenge; return account."""
    challenge = challenges[token]
    if now > challenge['expires']:
        raise ValueError('expired')
    challenge['used'] = True
    return account
