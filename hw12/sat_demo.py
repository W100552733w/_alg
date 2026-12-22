"""Iterative CNF truth-table enumeration using itertools.product."""

from itertools import product


class CNFSolver:
    def __init__(self, label: str, expression: str, clauses: list[list[tuple[str, bool]]]):
        self.label = label
        self.expression = expression
        self.clauses = clauses
        # 收集並排序所有不重複的變數名稱
        self.variables = sorted({var for clause in clauses for var, _ in clause})

    def is_satisfied(self, env: dict[str, bool]) -> bool:
        """檢查目前指派是否讓所有子句都為 True"""
        for clause in self.clauses:
            # 只要該子句中沒有任何一個文字為 True，整條公式即為 False（短路返回）
            if not any(env[var] == expected for var, expected in clause):
                return False
        return True

    def solve(self) -> None:
        total = 1 << len(self.variables)  # 等價於 2 ** len(self.variables)
        print(f"[{self.label}] {self.expression}")

        # 用 itertools.product 取代遞迴，依序產生 (False, True) 的所有組合
        for step, combo in enumerate(product((False, True), repeat=len(self.variables)), start=1):
            env = dict(zip(self.variables, combo))
            state_str = ", ".join(f"{var}={val}" for var, val in env.items())
            ok = self.is_satisfied(env)

            print(f"  {step}. {state_str} -> {ok}")

            if ok:
                print(f"  Result: SAT | checked {step}/{total}")
                return

        print(f"  Result: UNSAT | checked {total}/{total}")


def main() -> None:
    case_a = CNFSolver(
        label="Case A",
        expression="(x OR y) AND NOT x",
        clauses=[[("x", True), ("y", True)], [("x", False)]],
    )
    case_b = CNFSolver(
        label="Case B",
        expression="(x OR y) AND NOT x AND NOT y",
        clauses=[[("x", True), ("y", True)], [("x", False)], [("y", False)]],
    )

    case_a.solve()
    print()
    case_b.solve()


if __name__ == "__main__":
    main()
