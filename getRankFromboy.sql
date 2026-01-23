SELECT
    rank,
    name
FROM
    Rank
INNER JOIN Divas
    ON Divas.id = Rank.divaID
WHERE
    queenID = ?
AND
    fromDiva = 0