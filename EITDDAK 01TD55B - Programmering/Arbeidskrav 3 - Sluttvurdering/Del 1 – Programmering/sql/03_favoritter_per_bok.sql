-- Hvilke bøker har favoritter? Ta også med bøkene med null favoritter.
SELECT b.navn AS bok, COUNT(f.referanse) AS antall_favoritter
FROM boker AS b
LEFT JOIN vers AS v ON v.bok_id = b.bok_id
LEFT JOIN favoritter AS f ON f.referanse = v.referanse
GROUP BY b.bok_id, b.navn
ORDER BY antall_favoritter DESC, b.navn;
