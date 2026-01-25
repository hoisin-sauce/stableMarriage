SELECT
    rank,
    queenID
FROM
    Rank
INNER JOIN Queen
    ON Queen.id = Rank.queenID
WHERE
    divaID = :diva
AND
    fromDiva = 1