def report_score(module_name: str, passed: int, total: int = 3):
    print(f"[{module_name}] score: {passed} / {total}")
    if passed < total:
        raise SystemExit(1)
