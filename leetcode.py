import ast
import inspect
from typing import List

class Solution:
    def minimumCost(self, cost: List[int]) -> int:
        cost.sort(reverse=True)
        return sum(cost[i] for i in range(len(cost)) if (i + 1) % 3 != 0)

def run_framework(testcase_file: str):
    sol = Solution()
    methods = [
        attr for attr in dir(sol)
        if inspect.ismethod(getattr(sol, attr)) and not attr.startswith("__")
    ]

    if not methods:
        print("Error: No valid method found in Solution class.")
        return

    target_method_name = methods[0] # Picks the first available method
    target_method = getattr(sol, target_method_name)
    print(f"Using method: {target_method_name}\n")

    try:
        with open(testcase_file, 'r') as f:
            content = f.read()
            raw_cases = content.split("---")
            case_num = 1
            for raw_case in raw_cases:
                lines = [
                    line.strip() for line in raw_case.strip().splitlines()
                    if line.strip() and not line.strip().startswith("#")
                ]

                if not lines:
                    continue

                try:
                    # Evaluate each line into its native Python type
                    args = [ast.literal_eval(line) for line in lines]

                    # Execute dynamically passing parameters
                    result = target_method(*args)
                    print(f"Case {case_num}: Inputs={args} -> Result={result}")
                except Exception as e:
                    print(f"Case {case_num}: Execution Error -> {e}")

                case_num += 1
    except FileNotFoundError:
        print(f"Error: File '{testcase_file}' not found.")

if __name__ == "__main__":
    run_framework("testcase.txt")