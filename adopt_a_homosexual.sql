SELECT
    name,
    alias,
    style,
    limits,
    photographConsent
FROM
    Queen
WHERE
    id IN (
        SELECT
            queenID
        FROM
            Rank
        INNER JOIN Divas
            ON Rank.divaID = Divas.id
        WHERE
            Divas.name = :name
    )