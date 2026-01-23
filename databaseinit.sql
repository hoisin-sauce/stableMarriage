DROP TABLE IF EXISTS Queen;
DROP TABLE IF EXISTS Divas;
DROP TABLE IF EXISTS Rank;

CREATE TABLE Queen (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    alias TEXT,
    style TEXT,
    limits TEXT,
    photographConsent INT -- 0 for false and 1 for true
);

CREATE TABLE Divas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    alias TEXT,
    style TEXT,
    notes TEXT
);

CREATE TABLE Rank (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    queenID INT,
    divaID INT,
    rank INT,
    fromDiva INT -- 0 for false and 1 for true and why not a cheeky 2 for it being final
);