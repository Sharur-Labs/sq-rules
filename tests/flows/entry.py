from .reader import restore


def ingest(data):
    alias = data
    return restore(alias)


def branch(record):
    preview(record)
    return restore(record)


def preview(record):
    return record
