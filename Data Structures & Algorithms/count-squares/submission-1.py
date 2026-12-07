class CountSquares:

    def __init__(self):
        self.all_points = defaultdict(int)

    def add(self, point: List[int]) -> None:
        self.all_points[tuple(point)]+=1        

    def count(self, point: List[int]) -> int:
        # i have a new point= [x1, y1] , now consider every point in self.all_points as a diagonal of the square.
        # detect diagonals will be like x and y difference will be of the same length 
        cnt = 0
        x, y = point
        for x1, y1 in self.all_points.keys():
            diffx, diffy = abs(x-x1), abs(y-y1)
            if diffx != diffy or diffx == 0 or diffy == 0 :
                continue
            c1 = (x, y1)
            c2 = (x1, y)
            if c1 in self.all_points and c2 in self.all_points:
                cnt += self.all_points[(x1, y1)] * self.all_points[c1] * self.all_points[c2]
        return cnt