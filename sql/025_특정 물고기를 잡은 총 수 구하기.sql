SELECT * FROM fish_info;

SELECT * FROM fish_name_info;

SELECT count(*) as FISH_COUNT
from fish_info a
left join fish_name_info b
on a.FISH_TYPE = B.FISH_TYPE
where b.FISH_NAME in ('BASS','SNAPPER');