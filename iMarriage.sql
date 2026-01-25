SELECT
    Divas.name,
    Queen.name
FROM
    Rank
INNER JOIN Divas
    ON Divas.id = Rank.divaID
INNER JOIN Queen
    ON Queen.id = Rank.queenID
WHERE
    Rank.fromDiva = 2

