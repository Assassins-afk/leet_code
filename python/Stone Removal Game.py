class Solution:
    def canAliceWin(self, n: int) -> bool:
        stones = n
        take = 10
        alice_turn = True

        while True:
            if stones < take:
                if alice_turn:
                    return False
                else:
                    return True

            stones -= take
            take -= 1
            alice_turn = not alice_turn