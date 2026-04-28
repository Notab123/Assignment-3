class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def two_sum(nums, target):
    d = {}
    for i, n in enumerate(nums):
        diff = target - n
        if diff in d:
            return [d[diff], i]
        d[n] = i
    return []

def first_uniq_char(s):
    c = {}
    for ch in s:
        c[ch] = c.get(ch, 0) + 1
    
    for i in range(len(s)):
        if c[s[i]] == 1:
            return i
    return -1

def is_isomorphic(s, t):
    if len(s) != len(t):
        return False
    
    d1 = {}
    d2 = {}
    
    for c1, c2 in zip(s, t):
        if c1 in d1 and d1[c1] != c2:
            return False
        if c2 in d2 and d2[c2] != c1:
            return False
        d1[c1] = c2
        d2[c2] = c1
        
    return True

def is_happy(n):
    visited = set()
    while n != 1 and n not in visited:
        visited.add(n)
        s = 0
        while n > 0:
            s += (n % 10) ** 2
            n //= 10
        n = s
    return n == 1

def level_order(root):
    if not root:
        return []
    
    res = []
    q = [root]
    
    while q:
        level = []
        for _ in range(len(q)):
            node = q.pop(0)
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        res.append(level)
    return res

def max_depth(root):
    if not root:
        return 0
    return max(max_depth(root.left), max_depth(root.right)) + 1

def is_symmetric(root):
    if not root:
        return True
    
    def check(t1, t2):
        if not t1 and not t2:
            return True
        if not t1 or not t2:
            return False
        return t1.val == t2.val and check(t1.left, t2.right) and check(t1.right, t2.left)
    
    return check(root.left, root.right)

def longest_consecutive(root):
    res = 0
    
    def dfs(node, p_val, length):
        nonlocal res
        if not node:
            return
        
        if node.val == p_val + 1:
            length += 1
        else:
            length = 1
            
        res = max(res, length)
        dfs(node.left, node.val, length)
        dfs(node.right, node.val, length)
        
    if not root:
        return 0
    dfs(root, root.val - 1, 0)
    return res

def sort_colors(nums):
    l = 0
    m = 0
    r = len(nums) - 1
    
    while m <= r:
        if nums[m] == 0:
            nums[l], nums[m] = nums[m], nums[l]
            l += 1
            m += 1
        elif nums[m] == 1:
            m += 1
        else:
            nums[r], nums[m] = nums[m], nums[r]
            r -= 1

def quick_sort(nums):
    def partition(low, high):
        p = nums[high]
        i = low - 1
        for j in range(low, high):
            if nums[j] <= p:
                i += 1
                nums[i], nums[j] = nums[j], nums[i]
        nums[i + 1], nums[high] = nums[high], nums[i + 1]
        return i + 1

    def sort(low, high):
        if low < high:
            pi = partition(low, high)
            sort(low, pi - 1)
            sort(pi + 1, high)
            
    sort(0, len(nums) - 1)

def merge_sort(nums):
    if len(nums) > 1:
        mid = len(nums) // 2
        left = nums[:mid]
        right = nums[mid:]
        
        merge_sort(left)
        merge_sort(right)
        
        i = j = k = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                nums[k] = left[i]
                i += 1
            else:
                nums[k] = right[j]
                j += 1
            k += 1
            
        while i < len(left):
            nums[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            nums[k] = right[j]
            j += 1
            k += 1

def heap_sort(nums):
    def heapify(n, i):
        large = i
        l = 2 * i + 1
        r = 2 * i + 2
        
        if l < n and nums[l] > nums[large]:
            large = l
        if r < n and nums[r] > nums[large]:
            large = r
            
        if large != i:
            nums[i], nums[large] = nums[large], nums[i]
            heapify(n, large)
            
    n = len(nums)
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    for i in range(n - 1, 0, -1):
        nums[i], nums[0] = nums[0], nums[i]
        heapify(i, 0)

if __name__ == "__main__":
    print("1)", two_sum([2, 7, 11, 15], 9))
    print("2)", first_uniq_char("leetcode"), first_uniq_char("loveleetcode"))
    print("3)", is_isomorphic("egg", "add"))
    print("4)", is_happy(19))
    
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)
    
    print("5)", level_order(root))
    print("6)", max_depth(root))
    
    t = TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)), TreeNode(2, TreeNode(4), TreeNode(3)))
    print("7)", is_symmetric(t))
    
    t2 = TreeNode(1)
    t2.right = TreeNode(3)
    t2.right.left = TreeNode(2)
    t2.right.right = TreeNode(4)
    t2.right.right.right = TreeNode(5)
    print("8)", longest_consecutive(t2))
    
    arr = [2, 0, 2, 1, 1, 0]
    sort_colors(arr)
    print("9)", arr)
    
    arr2 = [3, 6, 8, 10, 1, 2, 1]
    quick_sort(arr2)
    print("10)", arr2)
    
    arr3 = [3, 6, 8, 10, 1, 2, 1]
    merge_sort(arr3)
    print("11)", arr3)
    
    arr4 = [3, 6, 8, 10, 1, 2, 1]
    heap_sort(arr4)
    print("12)", arr4)
