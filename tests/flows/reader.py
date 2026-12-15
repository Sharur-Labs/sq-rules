import pickle


def restore(payload):
    return pickle.loads(payload)


def separate(control, stream):
    pickle.load(stream)
    return preview(control)


def preview(item):
    return item
