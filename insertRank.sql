INSERT INTO Rank(queenID, divaID, fromDiva, rank)
SELECT
    (
    SELECT
        id
    FROM
        Queen
    WHERE
        name=:queen
    ),
    id,
    :fromDiva,
    :rank
FROM
    Divas
WHERE
    name=:diva