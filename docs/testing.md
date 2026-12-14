# 如何測試解法

[回學習索引](readme.md)

先確認題目要求的輸出，再選比較方式。純函式通常比較回傳值；原地修改題需要檢查輸入容器；鏈結串列交集需要確認回傳的是同一個節點。

## 固定案例與參數化

多數題目使用固定案例。`pytest.mark.parametrize` 讓同一個測試函式套用多組輸入與預期結果；`pytest.param(..., id="empty-tree")` 則讓失敗訊息更容易辨認。

挑案例時，讓每組資料驗證不同理由：空樹驗證遞迴出口，只有根節點驗證葉節點，左右不對稱的樹驗證走訪順序。單純換一批數字通常不會增加太多檢查能力。

#202 的 10 組參數化案例使用 `actual is expected` 檢查回傳值是否為預期的 `True` 或 `False`。案例涵蓋起點為 1、經過多步到達 1，以及進入非 1 循環的輸入。[測試程式](../tests/math/test_lc_202_happy_number.py) · [快慢指標筆記](patterns/cycle-detection.md)

## 原地修改：檢查有效內容

#26、#27 原先只檢查回傳長度，現在也檢查修改後的前綴。否則即使程式回傳正確的 k，卻完全沒有寫入資料，測試仍可能通過。

```python
from src.array.lc_026_remove_duplicates_from_sorted_array import Solution

nums = [1, 1, 2]
k = Solution().removeDuplicates(nums)
assert k == 2
assert nums[:k] == [1, 2]
```

[#344](patterns/two-pointers.md#344--reverse-string) 的現有測試只比對回傳值。若程式回傳反轉後的新清單，原清單卻沒變，測試仍會通過。延伸建議是呼叫後直接檢查 `values == expected`，並依題意檢查回傳值為 `None`。目前實作回傳 `s`，因此後一項會失敗。

#88 要在呼叫後檢查 nums1。現有實作額外回傳 nums1，舊測試保留這個行為；新增案例驗證題目要求的原地修改。

#283 必須保留非零元素順序，並把零放到尾端，因此比較完整陣列，不做排序。現有 8 組參數化案例也檢查回傳值為 `None`，以及呼叫前後 `id(nums)` 相同。

```python
from src.array.lc_283_move_zeroes import Solution

nums = [0, 1, 0, 3, 12]
original_id = id(nums)
result = Solution().moveZeroes(nums)
assert result is None
assert nums == [1, 3, 12, 0, 0]
assert id(nums) == original_id
```

完整結果可檢查非零順序與尾端的零；物件身分可檢查呼叫者仍持有原本的 list，但不能證明演算法只使用 O(1) 額外空間，空間成本仍要閱讀實作判斷。

## 節點值與節點身分

#160 的 helper 讓兩條串列共用同一段尾端。測試使用 `actual is intersect_node`，不能只用 val 相等。#141 也需要把尾端真正接回前面的節點；值重複的線性串列不是環。

串列一般可轉回 list 比較，但有環的串列不能使用一直走到 None 的轉換器，否則會無限迴圈。

## 輸出可能不唯一

#257 的路徑和 #501 的眾數沒有指定順序，因此測試排序後比較。#94 等走訪題則必須比較原順序。

#108 目前固定比較層序樹形，對目前的中點策略有效。若引入另一個合法解法，建議改用「中序等於原陣列」和「每個節點兩側高度差不超過 1」，避免誤判其他合法形狀。

## Hypothesis：生成資料，再驗證性質

現有 #589、#590 生成 N 元樹，將迭代結果與測試內的遞迴參考解法比較。#559 則將三種最大深度實作與參考解法比較。這種做法也稱 differential testing：用不同實作交叉驗證同一份輸入。

#202 的 `test_is_happy_property` 以 `st.integers(min_value=1, max_value=2**31 - 1)` 生成合法正整數，使用 `==` 比較 Floyd 解法與 source 中集合版 `is_happy_oracle` 的結果。集合版記錄已出現的狀態，在到達 1 或遇到重複值時停止；它會使用額外集合空間。生成範圍包含上界，但不保證每次都產生上界，也不代表窮舉所有輸入。兩版本的數位平方和運算相似，仍須搭配固定案例檢查。

#219 逐對檢查索引和值，驗證限制搜尋距離的 `soultion_2`。固定案例則呼叫 `solution_1`。[測試程式](../tests/sliding_window/test_lc_219_contains_duplicate_2.py)

#594 枚舉短陣列的子序列，驗證字典計數的結果。#643 用 `@st.composite` 先生成陣列再選合法的 `k`，以逐窗重新求平均的參考解法檢查滾動總和，並透過 `pytest.approx(..., abs=1e-5)` 比較浮點數。[#594 測試](../tests/sliding_window/test_lc_594_longest_harmonious_subsequence.py) · [#643 測試](../tests/sliding_window/test_lc_643_maximum_average_subarray_1.py)

生成器將第 i 個節點接到索引小於 i 的父節點，既保持連通，也避免產生環。這樣生成的資料才符合樹的前提。#590 節點值使用索引；#559 另外生成整數值，因此兩者的資料範圍不完全相同。

`@given` 提供輸入，`@st.composite` 允許依先前產生的大小建立資料。發現失敗時，Hypothesis 會嘗試縮小案例，幫助定位錯誤；不保證找到數學上最小的反例。

參考解法也可能有錯，且若與正式解法太相似，可能共享同一個錯誤。因此仍保留人工可驗算的固定案例。

## 狀態機：測試操作之間的關係

#225 和 #232 已使用 `RuleBasedStateMachine`。除了生成數值，也生成不同順序的 push、pop、top/peek、empty，並與 Python list 模型同步比較。

```mermaid
stateDiagram-v2
    [*] --> Empty
    Empty --> Nonempty: push
    Nonempty --> Nonempty: push / peek / top
    Nonempty --> Nonempty: pop 後仍有資料
    Nonempty --> Empty: pop 最後一筆
```

`@rule` 宣告可執行操作；`@precondition` 讓 pop、peek、top 只在模型非空時執行。這符合目前測試採用的合法操作範圍。empty 在現有程式是可被選中的 rule，並非每一步都會自動執行的 invariant。

只測「先全部 push，再全部 pop」較難抓到 #232 的搬移時機錯誤。交錯操作才能檢查 output 尚有資料時，新加入的 input 是否仍排在後方。

## 執行方式

在專案根目錄執行：

```bash
poetry run pytest -q
poetry run pytest tests/sliding_window -q
poetry run pytest tests/math/test_lc_202_happy_number.py -q
poetry run pytest tests/array/test_lc_283_move_zeroes.py -q
poetry run pytest tests/queue/test_lc_232_implement_queue_using_stacks.py -q
poetry run pytest tests/tree/test_lc_559_maximum_depth_of_n_ary_tree.py -q
```

一般案例、生成資料、狀態機都由 pytest 收集。這些測試沒有量測執行效能；複雜度分析也不能由通過測試或執行秒數推導。
