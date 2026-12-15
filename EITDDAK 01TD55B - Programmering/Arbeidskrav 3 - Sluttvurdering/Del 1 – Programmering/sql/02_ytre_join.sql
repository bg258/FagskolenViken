-- Hvor mange ulike vers finnes per tema, også for temaer uten vers?
SELECT t.navn AS tema, COUNT(v.referanse) AS antall_vers
FROM tema AS t
LEFT JOIN vers AS v ON v.tema_id = t.tema_id
GROUP BY t.tema_id, t.navn
ORDER BY antall_vers DESC, t.navn;
