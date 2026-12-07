class CountSquares:

    def __init__(self):
        self.all_points = defaultdict(int)

    def add(self, point: List[int]) -> None:
        self.all_points[tuple(point)]+=1        

    def count(self, point: List[int]) -> int:
        # i have a new point= [x1, y1] , now consider every point in self.all_points as a diagonal of the square.
        # detect diagonals will be like x and y difference will be of the same length 
        cnt = 0
        px, py = point
        for (x, y), freq in self.all_points.items():
            diffx, diffy = abs(px - x), abs(py - y)
            # must be a real diagonal: equal offsets, nonzero
            if diffx != diffy or diffx == 0 or diffy==0:
                continue
            c1, c2 = (px, y), (x, py)
            if c1 in self.all_points and c2 in self.all_points:
                cnt += freq * self.all_points[c1] * self.all_points[c2]
        return cnt



    def _is_a_square_diagonal(self, point1, point2):
        x1, y1 = point1[0], point1[1]
        x2, y2 = point2[0], point2[1]
        
        return (abs(x2-x1), abs(y2-y1))
