from . import utils
from typing import List


class InvalidIndexException(Exception):

    def __init__(self, msg):
        self.msg = msg

    def __str__(self):
        return self.msg


class IndexOutOfRangeException(Exception):

    def __init__(self, msg):
        self.msg = msg

    def __str__(self):
        return self.msg


class InvalidStrandException(Exception):

    def __init__(self, msg):
        self.msg = msg

    def __str__(self):
        return self.msg

# class Node


class Node:

    son: list
    fail: None
    press: list
    valid: bool
    info: str
    tag: int
    # parent:None

    def __init__(self, size=2) -> None:
        """[summary]

        Args:
            size (int, optional): [description]. Defaults to 2.
        """
        self.son = [None]*size
        self.fail = None
        self.press = [None]*size
        self.valid = True
        self.info = ""
        self.tag = None
        # self.parent = self

    def __str__(self) -> str:
        """[summary]

        Returns:
            str: [description]
        """
        # return "son:"+str(self.son)+" \tfail:"+str(self.fail)+" \tpress:"+str(self.press)
        ans = "%10s" % self.info + ",\t"
        for s in self.son:
            if s is not None:
                ans += "%10s" % s.info
            else:
                ans += "%10s" % "None"
            ans += ",\t"
        if (self.fail is not None):
            ans += "fail=%10s" % self.fail.info + ",\t"
        else:
            ans += "fail=%10s" % "None" + ",\t"
        for s in self.press:
            if s is not None:
                ans += "%10s" % s.info
            else:
                ans += "%10s" % "None"
            ans += ",\t"

        return ans


def ListtoStr(_list):
    if _list is None:
        return None
    return "".join(["ATCG"[i] for i in _list])


class Trie:
    """A trie that stores the patterns of all invalid strands."""

    def __init__(self, size=2, primer_l="", primer_r="") -> None:
        """[summary]

        Args:
            size (int, optional): [description]. Defaults to 2.
        """
        self.size = size
        self.root = Node(size)
        # self.root.parent = None
        self.all_nodes = [self.root]
        self.all_strands: list[str] = []
        self.primer_l = primer_l
        self.primer_r = primer_r
        self.primer_l_list = Trie.strand_to_list(self.primer_l)
        self.primer_r_list = Trie.strand_to_list(self.primer_r)
        # self.list_to_strand = utils.list_to_strand
        # self.strand_to_list = utils.strand_to_list

    @staticmethod
    def list_to_strand(str_list: list) -> str:
        """Convert a list of integers to a DNA strand string

        Returns the DNA strand string.
        """
        return utils.list_to_strand(str_list)

    @staticmethod
    def strand_to_list(strand: str) -> List[int]:
        """Convert a DNA strand to a list of integers

        Returns the DNA strand string. This might raise an exception if the strand contains invalid nt.
        """
        return utils.strand_to_list(strand)

    def try_add_strand(self, strand: str) -> None:
        """Try to add a strand to the trie

        The strand might be removed later during `add_ok` if it contains other added strand.
        """
        self.all_strands.append(strand)

    def try_add_strand_via_list(self, str_list: list) -> None:
        """Try to add a strand in list form."""
        self.try_add_strand(self.list_to_strand(str_list))

    def add_ok(self):
        """Complete the strand, remove duplicated strands

        Obsolete and should never be called.
        """
        raise NotImplementedError()
        _rm = []
        for i in self.all_strands:
            for j in self.all_strands:
                if i != j and i.find(j) != -1:
                    _rm.append(i)
                    break
        for i in _rm:
            self.all_strands.remove(i)
        for i in self.all_strands:
            self.add_strand(i)

    def add_strand(self, strand: str):
        """Add a DNA strand to the trie."""
        now = self.root  # now is the pointer used to traverse the tree
        info = []
        _list = self.strand_to_list(strand)
        for item in _list:
            info.append(str(item))
            if now.son[item] is None:
                now.son[item] = Node(self.size)
                self.all_nodes.append(now.son[item])
                # now.son[item].parent = now
                now.son[item].info = ",".join(info)
                now.son[item].tag = item
                # now.son[item].parent = now
            now = now.son[item]
        # We have reached the leaf node. Mark it as the end of an invalid strand.
        now.valid = False

    def walk_print(self, now: Node):
        """DFS from the `now` node

        For debugging only.
        """
        print(now)
        for i in range(self.size):
            if now.son[i] is not None:
                self.walk_print(now.son[i])

    def _str(self):
        """Debug only"""
        return "Trie"

    def calculateFail(self):
        """Build the AC automaton
        """
        cQueue = [self.root]
        i = 0
        self.root.fail = None
        while i < len(cQueue):
            now = cQueue[i]
            for s in range(self.size):
                if now.son[s] is not None:
                    cQueue.append(now.son[s])
                    f = now.fail
                    while (f is not None and f.son[s] is None):
                        f = f.fail
                    if (f is None):
                        now.son[s].fail = self.root
                    else:
                        now.son[s].fail = f.son[s]
            i += 1

    def calculateInvalid(self):
        """Set any strand that contains an invalid substring invalid
        """
        cQueue = [self.root]
        i = 0
        self.root.fail = None
        while i < len(cQueue):
            now = cQueue[i]
            for s in range(self.size):
                if now.son[s] is not None:
                    cQueue.append(now.son[s])
                    f = now.fail
                    if (f is None):
                        pass
                    elif not f.valid:
                        now.valid = False
            i += 1

    def calculatePress(self):
        """Build a trie automaton for invalid DNA strands
        """
        cQueue = [self.root]
        i = 0
        self.root.fail = None
        while i < len(cQueue):
            now = cQueue[i]
            for s in range(self.size):
                if now.son[s] is not None:
                    cQueue.append(now.son[s])
                    now.press[s] = now.son[s]
                else:
                    f = now.fail
                    while (f is not None and f.son[s] is None):
                        f = f.fail
                    if (f is None):
                        now.press[s] = self.root
                    else:
                        now.press[s] = f.son[s]
            i += 1

    def calculateDp(self, depth):
        """Count the valid strands for all nodes and a given depth.

        Args:
            depth (int): the depth
        """

        dp = {}

        # Set the values for simple cases (i.e., depth == 0)
        if True:
            p_node = self.root
            p_ok = True
            if not p_node.valid:
                p_ok = False
            for item in self.primer_r_list:
                p_node = p_node.press[item]
                if not p_node.valid:
                    p_ok = False
                    print("Error: primer error", p_node.info)
            # if not p_ok: print("Error: primer error", self.primer_r_list)

        for node in self.all_nodes:
            p_node = node
            p_ok = True
            if not p_node.valid:
                p_ok = False
            for item in self.primer_r_list:
                p_node = p_node.press[item]
                if not p_node.valid:
                    p_ok = False
            dp[(0, node)] = 1 if p_ok else 0

        # primer_node = self.root
        # for item in self.primer_r_list:
        #     primer_node = primer_node.son[item]

        # dp[(0, primer_node)] = 1

        # cQueue = [self.root]
        # i = 0
        # while i < len(cQueue):
        #     now = cQueue[i]
        #     if dp[(0, now.fail)] ==1:
        #         dp[(0, now)] = 1
        #     for s in range(self.size):
        #         if now.son[s] is not None:
        #             cQueue.append(now.son[s])
        #     i += 1

        # for node in self.all_nodes:
        #     dp[(0, node)] = 0
        #     if node.parent is not None:
        #         if dp[(0, node.fail)]

        # print(self.all_nodes)
        for i in range(1, depth):
            for node in self.all_nodes:
                ans = 0
                for s in range(self.size):
                    # if i <= len(self.primer_r_list) and s != self.primer_r_list[-i]:
                    #     # dp[(i-1, )]
                    #     pass
                    # else:
                    ans += dp[(i-1, node.press[s])]
                dp[(i, node)] = ans if node.valid else 0
                # print(i, node.info, dp[(i,node)])
        self.dp = dp

    def get_index(self, strand: str) -> int:
        """Return the index of the given strand

        The returned number is 0-based.
        """
        # if Str is None: return None
        now = self.root
        for item in self.primer_l_list:
            now = now.press[item]
        chain = [now]
        ans = 1
        _list = self.strand_to_list(strand)
        for s in _list:
            chain.append(chain[-1].press[s])
            if not chain[-1].valid:
                raise InvalidStrandException(strand)
        for i in range(len(_list)):
            for j in range(_list[i]):
                ans += self.dp[(len(_list) - i - 1, chain[i].press[j])]
        return ans - 1  # minus 1 because `ans` is 1-based

    def get_strand(self, index: int, strlen: int) -> str:
        """Return the `index`-th valid strand of length `strlen`

        `index` is 0-based.
        """
        now = self.root
        for item in self.primer_l_list:
            now = now.press[item]

        if index is None:
            raise InvalidIndexException("Trie.getStr: none index")

        index += 1
        if index <= 0:
            raise IndexOutOfRangeException("Trie.getStr: too small index")

        if index > self.dp[(strlen, now)]:
            raise IndexOutOfRangeException("Trie.getStr: too big index")

        ans = []
        rest = index
        for i in range(strlen):
            depth = strlen - i - 1
            for j in range(self.size):
                if rest > self.dp[(depth, now.press[j])]:
                    rest -= self.dp[(depth, now.press[j])]
                else:
                    ans.append(j)
                    now = now.press[j]
                    break
        return self.list_to_strand(ans)

    def get_trie_edge_structure(self, depth = 100) -> list:
        """
        This function is only to work with the visualization
        You can remove it when speed testing
        """

        trie_edge = []
        press_edge = []
        pass
        cQueue = [self.root]
        infoQueue = [self.root.info]
        i = 0
        self.root.fail = None
        while i < len(cQueue):
            now = cQueue[i]
            for s in range(self.size):
                if now.son[s] is not None:
                    cQueue.append(now.son[s])
                    infoQueue.append(now.son[s].info)
            i += 1
        id_to_vertice = {id(cQueue[i]):i for i in range(len(cQueue))}
        for i in range(len(cQueue)):
            now = cQueue[i]
            for s in range(self.size):
                if now.son[s] is not None:
                    trie_edge.append([i, id_to_vertice[id(now.son[s])], s])
                if now.press[s] is not None:
                    press_edge.append([i, id_to_vertice[id(now.press[s])], s])
        # print(infoQueue)
        # print(trie_edge)
        # print(press_edge)
        dpQueue = [[self.dp[(i,n)] for i in range(depth)] for n in cQueue]
        return [infoQueue, trie_edge, press_edge, dpQueue]