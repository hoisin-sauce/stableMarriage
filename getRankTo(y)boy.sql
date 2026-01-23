SELECT
    rank,
    name
FROM
    Rank
INNER JOIN Queen
    ON Queen.id = Rank.queenID
WHERE
    divaID = ?
AND
    fromDiva = 1