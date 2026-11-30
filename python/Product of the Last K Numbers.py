class ProductOfNumbers:

    def __init__(self):
        # Префиксные произведения; начинаем с 1 для удобства
        self.prefix = [1]

    def add(self, num: int) -> None:
        if num == 0:
            # При нуле сбрасываем префиксы — все произведения,
            # включающие этот ноль, будут нулевыми
            self.prefix = [1]
        else:
            self.prefix.append(self.prefix[-1] * num)

    def getProduct(self, k: int) -> int:
        # Если k больше числа элементов после последнего нуля,
        # значит в отрезок попадает ноль
        if k >= len(self.prefix):
            return 0
        return self.prefix[-1] // self.prefix[-1 - k]


# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)