SELECT
    rank,
    divaID
FROM
    Rank
INNER JOIN Divas
    ON Divas.id = Rank.divaID
WHERE
    queenID = :queen
AND
    fromDiva = 0