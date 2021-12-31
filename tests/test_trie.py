from triencoder.encodingpack.trie import Trie, IndexOutOfRangeException, InvalidStrandException
from triencoder.encodingpack.rotation_code import RotationCode


def test_trie():

    a = Trie(4)
    b = RotationCode(4)
    a.add_strand("AA")
    a.add_strand("TT")
    a.add_strand("CC")
    a.add_strand("GG")
    a.calculateFail()
    a.calculatePress()
    a.calculateDp(4)

    try:
        trie_code = a.get_strand(-1, 3)
        assert False
    except IndexOutOfRangeException as e:
        print(e)
    except BaseException:
        assert False

    for i in range(4 * 3 * 3):

        trie_code = a.get_strand(i, 3)
        rota_code = b.encode(i + 1, 3)  # rotation code is 1-based
        assert trie_code == Trie.list_to_strand(rota_code)

        trie_decode = a.get_index(trie_code)
        rota_decode = b.decode(rota_code)
        assert trie_decode == rota_decode - 1

    try:
        trie_code = a.get_strand(4 * 3 * 3, 3)
        assert False
    except IndexOutOfRangeException as e:
        print(e)
    except BaseException:
        assert False


def test_trie_internal1():
    a = Trie(3)  # In a 3-based coding, only ATC are valid nt.
    a.add_strand("CTC")
    a.add_strand("TTC")
    a.add_strand("CTTC")
    # a.walkPrint(a.root)
    a.calculateFail()
    a.calculatePress()
    a.walk_print(a.root)
    # a.calculateDp(300)


def test_trie_internal2():
    a = Trie(2)  # In a 2-based coding, only AT are valid nt.
    a.add_strand("AT")
    a.calculateFail()
    a.calculatePress()
    a.calculateDp(4)


def test2_trie_internal3():
    a = Trie(4)
    a.add_strand("AA")
    a.add_strand("TT")
    a.add_strand("CC")
    a.add_strand("GG")
    a.calculateFail()
    a.calculatePress()
    a.calculateDp(4)
    print(a.get_index(Trie.list_to_strand([0, 1])))
    print(a.get_index(Trie.list_to_strand([0, 2])))
    print(a.get_index(Trie.list_to_strand([0, 3])))
    print(a.get_index(Trie.list_to_strand([1, 0])))
    print(a.get_index(Trie.list_to_strand([1, 2])))
    print(a.get_index(Trie.list_to_strand([1, 3])))

    try:
        print(a.get_index(Trie.list_to_strand([1, 1])))
        assert False
    except InvalidStrandException:
        pass

    print(a.get_index(Trie.list_to_strand([0, 1, 0])))
    print(a.get_index(Trie.list_to_strand([0, 1, 2])))
    print(a.get_index(Trie.list_to_strand([0, 1, 3])))
    print(a.get_index(Trie.list_to_strand([0, 2, 0])))
    print(a.get_index(Trie.list_to_strand([0, 2, 1])))
    print(a.get_index(Trie.list_to_strand([0, 2, 3])))
    print(a.get_index(Trie.list_to_strand([0, 3, 0])))
    print(a.get_index(Trie.list_to_strand([0, 3, 1])))
    print(a.get_index(Trie.list_to_strand([0, 3, 2])))
    print(a.get_index(Trie.list_to_strand([1, 0, 1])))

    for i in range(36):
        assert i == a.get_index(a.get_strand(i, 3))

    try:
        a.get_index(a.get_strand(36, 3))
        assert False
    except IndexOutOfRangeException:
        pass
