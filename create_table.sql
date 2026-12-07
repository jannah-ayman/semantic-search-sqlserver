-- Run in SSMS. This drops the old Movies table and creates a new one for the new dataset.
USE VectorDemo;
GO

DROP TABLE IF EXISTS Movies;
GO

CREATE TABLE Movies (
    Id           INT IDENTITY(1,1) PRIMARY KEY,
    Title        NVARCHAR(300)  NOT NULL,
    ReleasedYear NVARCHAR(10)   NULL,
    Rating       FLOAT          NULL,
    Director     NVARCHAR(300)  NULL,
    ShortSummary NVARCHAR(MAX)  NULL,
    Summary      NVARCHAR(MAX)  NULL,
    Embedding    VECTOR(384)    NOT NULL
);
GO