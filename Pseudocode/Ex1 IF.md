START
INPUT quantity
SET total = 35*quantity
OUTPUT total
END

START
INPUT x
IF x >= threshold THEN
    OUTPUT "YES"
ELSE
    OUTPUT "NO"
ENd IF
ENd

START
INPUT quantity
SET total = 50*quantity
IF quantity >= 3 THEN
    SET discount = total*0.10
ELSE
    SET discount = 0
END IF
SET net = total - discount
OUTPUT net
END

START
TNRUT quantity
SET total = quantity * 30
IF quantity >= 4 THEN
    SET discount = total
ELSE
    SET discount = 0
END IF
SET net - total - discount
OUT total
OUT discount
OUT net
END

START
    TNRUT total
    IF total >= 500 THEN
        OUT "ส่งฟรี"
    ELSE
        OUT "มีค่าส่ง"
    END IF
END