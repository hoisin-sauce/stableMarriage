SELECT
    name,
    alias,
    style,
    notes
FROM
    Divas
WHERE
    id IN (
        SELECT
            divaID
        FROM
            Rank
        INNER JOIN Queen
            ON Queen.id = Rank.queenID
        WHERE
            Queen.name = :name
    )