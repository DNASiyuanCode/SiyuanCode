class Node:

    son:list
    fail:None
    press:list
    valid:bool
    info:str
    # parent:None

    def __init__(self, size = 2) -> None:
        """[summary]

        Args:
            size (int, optional): [description]. Defaults to 2.
        """
        self.son = [None]*size
        self.fail = None
        self.press = [None]*size
        self.valid = True
        self.info = ""
        # self.parent = None

    def __str__(self) -> str:
        """[summary]

        Returns:
            str: [description]
        """
        # return "son:"+str(self.son)+" \tfail:"+str(self.fail)+" \tpress:"+str(self.press)
        ans = "%10s"%self.info+",\t"
        for s in self.son:
            if s is not None:
                ans += "%10s"%s.info
            else:
                ans += "%10s"%"None"
            ans += ",\t"
        if (self.fail is not None):
            ans += "fail=%10s"%self.fail.info+",\t"
        else:
            ans += "fail=%10s"%"None"+",\t"
        for s in self.press:
            if s is not None:
                ans += "%10s"%s.info
            else:
                ans += "%10s"%"None"
            ans += ",\t"

        return ans
def ListtoStr(l):
    if l is None:
        return None
    ans = ""
    for i in l:
        if i == 0:
            ans += "A"
        if i == 1:
            ans += "T"
        if i == 2:
            ans += "C"
        if i == 3:
            ans += "G"
    return ans

class Trie:
    """[summary]

    Returns:
        [type]: [description]
    """
    root:Node
    size:int = 2
    allNodes = []

    def __init__(self, size = 2) -> None:
        """[summary]

        Args:
            size (int, optional): [description]. Defaults to 2.
        """
        self.size = size
        self.root=Node(size)
        self.allNodes.append(self.root)
        self.allstr = []


    def tryAddString(self, tStr: list):
        self.allstr.append(tStr)
    
    def addOK(self):
        _rm = []
        for i in self.allstr:
            for j in self.allstr:
                if ListtoStr(i).find(ListtoStr(j))!=-1 and i != j:
                    _rm.append(i)
        for i in _rm:
            self.allstr.remove(_rm)
        for i in self.allstr:
            self.addString(i)

    def addString(self, tStr: list):
        """Add a string

        Args:
            tStr (list): list of int, 0 based

        """
        now = self.root
        info = []
        for item in tStr:
            info.append(str(item))
            if now.son[item] == None:
                now.son[item] = Node(self.size)
                self.allNodes.append(now.son[item])
                # now.son[item].parent = now
                now.son[item].info = ",".join(info)
            now = now.son[item]
        now.valid = False

    def walkPrint(self, now: Node):
        """[summary]

        Args:
            now (Node): [description]
        """
        print(now)
        for i in range(self.size):
            if now.son[i]!=None:
                self.walkPrint(now.son[i])

    def str(self):
        """[summary]

        Returns:
            [type]: [description]
        """
        return "Trie"

    def calculateFail(self):
        """[summary]
        """
        cQueue = [self.root]
        i:int = 0
        self.root.fail = None
        while i<len(cQueue):
            now = cQueue[i]
            for s in range(self.size):
                if now.son[s] is not None:
                    cQueue.append(now.son[s])
                    f = now.fail
                    while (f is not None and f.son[s] is None): f = f.fail
                    if (f is None):
                        now.son[s].fail = self.root
                    else:
                        now.son[s].fail = f.son[s]
            i+=1

    def calculateInvalid(self):
        """[summary]
        """
        cQueue = [self.root]
        i:int = 0
        self.root.fail = None
        while i<len(cQueue):
            now = cQueue[i]
            for s in range(self.size):
                if now.son[s] is not None:
                    cQueue.append(now.son[s])
                    f = now.fail
                    if (f is None):
                        pass
                    elif not f.valid :
                        now.valid = False
            i+=1



    def calculatePress(self):
        """[summary]
        """
        cQueue = [self.root]
        i:int = 0
        self.root.fail = None
        while i<len(cQueue):
            now = cQueue[i]
            for s in range(self.size):
                if now.son[s] is not None:
                    cQueue.append(now.son[s])
                    now.press[s] = now.son[s]
                else:
                    f = now.fail
                    while (f is not None and f.son[s] is None): f = f.fail
                    if (f is None): 
                        now.press[s] = self.root
                    else:
                        now.press[s] = f.son[s]
            i+=1

    def calculateDp(self,depth):
        """[summary]

        Args:
            depth ([type]): [description]
        """
        dp = {}
        for node in self.allNodes:
            if (node.valid):
                dp[(0,node)] = 1
            else:
                dp[(0,node)] = 0
        # print(self.allNodes)
        for i in range(1,depth):
            for node in self.allNodes:
                ans = 0
                for s in range(self.size):
                    ans += dp[(i-1,node.press[s])]
                if node.valid:
                    dp[(i,node)] = ans
                else:
                    dp[(i,node)] = 0
                # print(i, node.info, dp[(i,node)])
        self.dp = dp
    def getIndex(self, Str):
        """[summary]

        Args:
            Str ([type]): [description]

        Returns:
            [type]: [description]
        """
        if Str is None: return None
        chain = [self.root]
        ans = 1
        for s in Str:
            chain.append(chain[-1].press[s])
            if (not chain[-1].valid): return None
        for i in range(len(Str)):
            for j in range(Str[i]):
                ans += self.dp[(len(Str)-i-1,chain[i].press[j])]
        return ans

    def getStr(self, Index, Strlen):
        """[summary]

        Args:
            Index ([type]): [description]
            Strlen ([type]): [description]

        Returns:
            [type]: [description]
        """
        if Index is None: 
            print("Trie.getStr: none index")
            return None
        if Index <=0: 
            print("Trie.getStr: too small index")
            return None
        if Index > self.dp[(Strlen,self.root)]: 
            print("Trie.getStr: too big index")
            exit(0)
            return None
        ans = []
        now = self.root
        rest = Index
        for i in range(Strlen):
            for j in range(self.size):
                if (rest>self.dp[(Strlen-i-1,now.press[j])]):
                    rest -= self.dp[(Strlen-i-1,now.press[j])]
                else:
                    ans.append(j)
                    now = now.press[j]
                    break
        return ans

def test():
    a = Trie(3)
    a.addString([2,1,2])
    a.addString([1,1,2])
    a.addString([2,1,1,2])
    # a.walkPrint(a.root)
    a.calculateFail()
    a.calculatePress()
    a.walkPrint(a.root)
    # a.calculateDp(300)

def test1():
    a = Trie(2)
    a.addString([0,1])
    a.calculateFail()
    a.calculatePress()
    a.calculateDp(4)

def test2():
    a = Trie(4)
    a.addString([0,0])
    a.addString([1,1])
    a.addString([2,2])
    a.addString([3,3])
    a.calculateFail()
    a.calculatePress()
    a.calculateDp(4)
    print(a.getIndex([0,1]))
    print(a.getIndex([0,2]))
    print(a.getIndex([0,3]))
    print(a.getIndex([1,0]))
    print(a.getIndex([1,2]))
    print(a.getIndex([1,3]))
    
    print(a.getIndex([1,1])) #output None

    print(a.getIndex([0,1,0]))
    print(a.getIndex([0,1,2]))
    print(a.getIndex([0,1,3]))
    print(a.getIndex([0,2,0]))
    print(a.getIndex([0,2,1]))
    print(a.getIndex([0,2,3]))
    print(a.getIndex([0,3,0]))
    print(a.getIndex([0,3,1]))
    print(a.getIndex([0,3,2]))
    print(a.getIndex([1,0,1]))

    for i in range(38):
        print(a.getStr(i,3),a.getIndex(a.getStr(i,3)))
if __name__ == "__main__":
    # test()
    # test1()
    test2()