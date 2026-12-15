-- Hvilke tekster er lagret for de åtte versene i analyseutvalget?
SELECT v.referanse, t.navn AS tema, COUNT(x.oversettelseskode) AS antall_utgaver
FROM vers AS v
INNER JOIN tema AS t ON t.tema_id = v.tema_id
INNER JOIN verstekster AS x ON x.referanse = v.referanse
WHERE v.i_analyse = 1
GROUP BY v.referanse, t.navn
ORDER BY v.referanse;
