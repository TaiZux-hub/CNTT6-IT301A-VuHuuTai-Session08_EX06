from phat_ngay import Playlist, play_now


def values(playlist):
    result = []
    current = playlist.head
    while current is not None:
        result.append(current.value)
        current = current.next
    return result


def make_playlist():
    playlist = Playlist()
    for code in ["ZM001", "ZM002", "ZM003", "ZM004"]:
        playlist.add_last(code)
    return playlist


def test_move_middle_node_to_front_without_changing_size():
    playlist = make_playlist()

    assert play_now(playlist, "ZM003") is True
    assert values(playlist) == ["ZM003", "ZM001", "ZM002", "ZM004"]
    assert playlist.size == 4
    assert playlist.tail.value == "ZM004"


def test_move_tail_updates_tail_and_preserves_order():
    playlist = make_playlist()
    play_now(playlist, "ZM003")

    assert play_now(playlist, "ZM004") is True
    assert values(playlist) == ["ZM004", "ZM003", "ZM001", "ZM002"]
    assert playlist.tail.value == "ZM002"
    assert playlist.tail.next is None
    assert playlist.size == 4


def test_play_now_on_head_does_not_duplicate_node():
    playlist = make_playlist()

    assert play_now(playlist, "ZM001") is True
    assert values(playlist) == ["ZM001", "ZM002", "ZM003", "ZM004"]
    assert playlist.size == 4


def test_missing_code_leaves_playlist_unchanged():
    playlist = make_playlist()
    before = values(playlist)

    assert play_now(playlist, "ZM999") is False
    assert values(playlist) == before
    assert playlist.size == 4
    assert playlist.tail.value == "ZM004"


def test_empty_playlist_returns_false():
    playlist = Playlist()

    assert play_now(playlist, "ZM001") is False
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.size == 0
