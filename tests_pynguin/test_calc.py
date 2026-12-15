#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.letter_grade(score=True)
    assert var_0 == "F"


def test_1():
    var_69 = calc_.scholarship(gpa_val=False, credits=3360.85, has_violation=())
    assert var_69 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_69)


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x88\xe894j")


def test_3():
    var_69 = calc_.scholarship(gpa_val=True, credits=144, has_violation=set())
    assert var_69 == 0
    var_98 = calc_.total_score(
        att=var_69, lab=var_69, quiz1=var_69, quiz2=var_69, exam=var_69
    )
    assert var_98 == 0


def test_4():
    var_69 = calc_.scholarship(gpa_val=False, credits=3360.85, has_violation=())
    assert var_69 == 0


def test_5():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-2609, credits=True, has_violation={True, True, -504})


def test_6():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=153, credits="!\"I@&a0,&EY'@\x0ba&o", has_violation=list
        )


def test_7():
    var_129 = calc_.scholarship(gpa_val=3.0, credits=False, has_violation={})
    assert var_129 == 50
    var_130 = lambda *args, **kwargs: "A9a_SjB"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_129,
            lab=complex(3112.00113, 4283.8162),
            quiz1=var_130,
            quiz2=var_130,
            exam=False,
        )


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=(True, -70.37, 1944.36))


def test_9():
    var_69 = calc_.scholarship(gpa_val=False, credits=1418, has_violation={})
    assert var_69 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1239.25,
            lab=var_69,
            quiz1=var_69,
            quiz2=b")\x08\xd4a\xab\x19!M\x001",
            exam=var_69,
        )


@pytest.mark.xfail(strict=True)
def test_10():
    var_1 = calc_.scholarship
    var_38 = calc_.gpa(scores=[True])
    assert var_38 == pytest.approx(0.0, abs=0.01, rel=0.01)
    calc_.gpa(scores=var_1)


def test_11():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"O\xd0\x8b\xa8\x12\x1c\x92)\x89'\x0c\x92\x06t=\x85")


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=True, credits=-233, has_violation=int)


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"Z\xa6i\xd5\xe0#h\xf5\xfaVd\xeb\x84d\x93/i\x05\xe9")


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"@K\xee\xa04\x9e'\x8d\\\xe2+j\x8eY\ry\xc4")


def test_15():
    var_69 = calc_.scholarship(gpa_val=True, credits=144, has_violation=set())
    assert var_69 == 0
    var_98 = calc_.total_score(
        att=var_69, lab=var_69, quiz1=var_69, quiz2=var_69, exam=var_69
    )
    assert var_98 == 0
    var_101 = calc_.scholarship(
        gpa_val=var_98,
        credits=var_69,
        has_violation={3.8, "Оноо 0-100 хооронд байх ёстой: ", "ED<jTq$"},
    )
    assert var_101 == 0


def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"&Y\xdd\r>\xf8P\x7fJ\x03i\x16")


def test_17():
    var_69 = calc_.scholarship(gpa_val=True, credits=144, has_violation=set())
    assert var_69 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_69, lab=var_69, quiz1=var_69, quiz2=183, exam=var_69)


def test_18():
    var_69 = calc_.scholarship(gpa_val=True, credits=144, has_violation=set())
    assert var_69 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_69, lab=var_69, quiz1=-2766, quiz2=calc_.total_score, exam=bytes
        )


def test_19():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=-516.45,
            quiz1=b"\xffD\rL\xb2\x86`\xf4\x88+\x1e",
            quiz2=complex(-1129.29, -880.4),
            exam=-1319,
        )


def test_20():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=2444.28,
            quiz1=True,
            quiz2=complex(3044.4, -936.255121),
            exam={True},
        )


def test_21():
    var_69 = calc_.scholarship(gpa_val=True, credits=144, has_violation=set())
    assert var_69 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_69, lab=var_69, quiz1=1093.95, quiz2=set(), exam=var_69
        )


def test_22():
    var_129 = calc_.scholarship(gpa_val=3.0, credits=False, has_violation={})
    assert var_129 == 50


def test_23():
    var_69 = calc_.scholarship(gpa_val=True, credits=144, has_violation=set())
    assert var_69 == 0
    var_125 = repr
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_69, lab=var_69, quiz1=var_69, quiz2=-569.21, exam=var_125
        )


def test_24():
    var_69 = calc_.scholarship(gpa_val=True, credits=144, has_violation=set())
    assert var_69 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_69, lab=var_69, quiz1=var_69, quiz2=var_69, exam=-654.77
        )


def test_25():
    var_69 = calc_.scholarship(gpa_val=True, credits=144, has_violation=set())
    assert var_69 == 0
    var_98 = calc_.total_score(
        att=var_69, lab=var_69, quiz1=var_69, quiz2=var_69, exam=3
    )
    assert var_98 == 3
    var_128 = calc_.scholarship(gpa_val=var_98, credits=var_69, has_violation=False)
    assert var_128 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_98, lab=var_98, quiz1=var_98, quiz2=var_69, exam=var_128
        )


def test_26():
    var_69 = calc_.scholarship(gpa_val=True, credits=144, has_violation=set())
    assert var_69 == 0
    var_129 = calc_.scholarship(gpa_val=3.4, credits=883.0, has_violation=var_69)
    assert var_129 == 70


def test_27():
    var_69 = calc_.scholarship(gpa_val=True, credits=144, has_violation=set())
    assert var_69 == 0
    var_129 = 3.8
    var_130 = calc_.scholarship(gpa_val=var_129, credits=var_69, has_violation=var_69)
    assert var_130 == 50


@pytest.mark.xfail(strict=True)
def test_28():
    var_69 = calc_.scholarship(gpa_val=True, credits=144, has_violation=set())
    assert var_69 == 0
    var_129 = 3.940372555611441
    var_130 = calc_.scholarship(gpa_val=var_129, credits=1089.48, has_violation=var_69)
    assert var_130 == 100
    var_157 = calc_.letter_grade(score=var_129)
    assert var_157 == "F"
    calc_.scholarship(
        gpa_val=complex(-1515.1473, 341.5763),
        credits=var_69,
        has_violation=complex(-1877.88712, 2723.51),
    )
