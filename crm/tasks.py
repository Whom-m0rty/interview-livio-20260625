from .cache import summary_cache  # noqa: F401


def archive_collection(collection):
    """Archive a collection. Invoked from the admin bulk-archive action."""
    collection.is_archived = True
    collection.save()
    # Archiving changes which collections appear in the /collections/summary/
    # response.
