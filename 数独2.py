####优化后的代码
"""
数独求解器（优化版 + 显示所有解）
====================================
核心思想：回溯法 —— 试着填一个空格，填完递归去填下一个，
         走不通就回退（撤销），换一个数字再试。
"""
def solve_all(board, max_solutions=20):
    """求出并返回所有解（每个解是独立副本）。"""
    # ---- 三组集合：rows[r] / cols[c] / boxes[k] 记录该行/列/宫已出现的数字 ----
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    def box_id(r, c):
        """计算坐标 (r,c) 属于哪个 3x3 小宫（编号 0~8）。"""
        return (r // 3) * 3 + c // 3
    # 预扫描：把盘面上已有的数字登记进三个集合
    for r in range(9):
        for c in range(9):
            v = board[r][c]
            if v:  # 非 0 才算已填
                rows[r].add(v)
                cols[c].add(v)
                boxes[box_id(r, c)].add(v)
    solutions = []
    def is_valid(r, c, n):
        """判断数字 n 能否放在 (r,c)：行、列、宫都不能重复。查集合 O(1)。"""
        return (n not in rows[r] and
                n not in cols[c] and
                n not in boxes[box_id(r, c)])
    def bt():
        """回溯主体：填满一个解就存下来，然后继续探索其它分支。"""
        if len(solutions) >= max_solutions:
            return  # 达到上限，提前剪枝停止
        # 按顺序找第一个空格（简单起见不引入 MRV 启发式）
        r = c = -1
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    r, c = i, j
                    break
            if r != -1:
                break
        if r == -1:
            # 没有空格了 = 全部填满，把当前盘面深拷贝保存为一个解
            solutions.append([row[:] for row in board])
            return
        for n in range(1, 10):  # 逐个尝试 1~9
            if is_valid(r, c, n):
                # 填下去 + 登记占用
                board[r][c] = n
                rows[r].add(n)
                cols[c].add(n)
                boxes[box_id(r, c)].add(n)
                bt()  # 递归，继续填下一个空格
                # 回溯：撤销占用，恢复现场
                board[r][c] = 0
                rows[r].discard(n)
                cols[c].discard(n)
                boxes[box_id(r, c)].discard(n)
    bt()
    truncated = len(solutions) >= max_solutions
    return solutions, truncated

if __name__ == "__main__":
    # ==========在这里修改你的数独输入，0 代表空格，必须是 9x9 矩阵==========
    sudoku_board =[
    [0,2,0,6,0,8,0,0,0],
    [5,0,0,0,0,9,7,0,0],
    [0,0,4,0,0,0,0,1,0],
    [0,0,0,0,1,0,5,8,0],
    [0,0,0,0,0,0,0,0,0],
    [0,7,3,0,5,0,0,0,0],
    [0,1,0,0,0,0,3,0,0],
    [0,0,9,8,0,0,0,0,5],
    [0,0,0,3,0,6,0,9,0]
]
    # 开始求解：统计并打印所有解
    all_sols, truncated = solve_all(sudoku_board)
    if not all_sols:
        print("该数独无解")
    else:
        print(f"共找到 {len(all_sols)} 个解" + ("（已达到显示上限，实际可能更多）" if truncated else ""))
        for idx, sol in enumerate(all_sols, 1):
            print(f"\n--- 解 {idx} ---")
            for line in sol:
                print(line)
