# Old CSV exporter, no longer used
def export_csv(tasks):
    return "\n".join(t["title"] for t in tasks)
