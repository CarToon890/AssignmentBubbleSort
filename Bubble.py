class Bubbleorter:
    def __init__(self, nums):
        self.nums = nums
    
    def sort(self):
        n = len(self.nums)
        for i in range(n):
            swapped = False
            for j in range(0, n-i-1):
                if self.nums[j] > self.nums[j+1]:
                    self.nums[j], self.nums[j+1] = self.nums[j+1], self.nums[j]
                    swapped = True
            if not swapped:
                break
            print(f"After round {i+1}: {self.nums}")

    def display(self):
        print("Current data:", self.nums)

if __name__ == "__main__":
    nums = [64, 34, 25, 12, 22, 11, 90]
    sorter = Bubbleorter(nums)

    print("Before sorting:")
    sorter.display()

    print("\n")
    sorter.sort()
    print("\n")

    print("After sorting:")
    sorter.display()