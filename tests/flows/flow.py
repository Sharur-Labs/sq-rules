def forward(item):
    return item


def caller(item):
    forward(item)


def again(item):
    return again(item)


def mismatch(item):
    forward(0, item)


def target(item):
    return item


def target(item):
    return item


def dispatch(item):
    target(item)
