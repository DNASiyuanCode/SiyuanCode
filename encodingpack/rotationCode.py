"""[summary]

Returns:
    [type]: [description]
"""
class rotationCode:
    """[summary]

    Returns:
        [type]: [description]
    """
    size:int
    def __init__(self, size) -> None:
        """[summary]

        Args:
            size ([type]): [description]
        """
        self.size = size
    
    def encode(self, Index: int, Strlen: int) -> list:
        """[summary]

        Args:
            Index (int): [description]
            Strlen (int): [description]

        Returns:
            list: [description]
        """
        if Index is None: return None
        if (Index<=0): return None
        if (Index>4*3**(Strlen-1)): return None
        Index -= 1
        ans = []
        r = Index
        for i in range(Strlen):
            ans.append(r % (self.size-1))
            r //= (self.size-1)
        ans.reverse()
        if r==1: ans[0]+=self.size-1
        for i in range(Strlen-1):
            if ans[i+1]>=ans[i]: ans[i+1]+=1
        return ans
    
    def decode(self, Str: list) -> int:
        """[summary]

        Args:
            Str (list): [description]

        Returns:
            int: [description]
        """
        if Str is None: return None
        for i in range(len(Str)-1):
            if (Str[i]==Str[i+1]): return None
        ans = 0
        for i in range(len(Str)-1):
            if Str[i+1]>Str[i]: Str[i+1]-=1
        for i in range(len(Str)):
            ans *= (self.size-1)
            ans += Str[i]
        return ans +1


"""[summary]

Returns:
    [type]: [description]
"""
class BinaryUnit:
    """[summary]

    Returns:
        [type]: [description]
    """
    size:int
    def __init__(self, size) -> None:
        """[summary]

        Args:
            size ([type]): [description]
        """
        self.size = size
    
    def encode(self, Index: int, Strlen: int) -> list:
        """[summary]

        Args:
            Index (int): [description]
            Strlen (int): [description]

        Returns:
            list: [description]
        """
        if Index is None: return None
        if (Index<=0): return None
        if (Index>self.size**(Strlen)): return None
        ans = []
        r = Index
        for i in range(Strlen):
            ans.append(r % (self.size))
            r //= (self.size)
        ans.reverse()
        return ans
    
    def decode(self, Str: list) -> int:
        """[summary]

        Args:
            Str (list): [description]

        Returns:
            int: [description]
        """
        if Str is None: return None
        ans = 0
        for i in range(len(Str)):
            ans *= (self.size)
            ans += Str[i]
        return ans

        
