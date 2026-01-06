import psutil

def get_cpu_usage():
    return psutil.cpu_percent(interval=1)

def get_memory_usage():
    memory = psutil.virtual_memory()
    return {
        "total_mb": memory.total // (1024 * 1024),
        "used_mb": memory.used // (1024 * 1024),
        "usage_percent": memory.percent
    }
