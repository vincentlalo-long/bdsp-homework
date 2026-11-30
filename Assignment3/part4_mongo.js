// IT4931 - BigData Storage and Processing - Assignment 3
// Part 4: MongoDB Indexing and Query Performance (Experiment E3)

print("=== PART 4: MONGODB VERIFY & INDEX BENCHMARK ===");

// 1. Verify document count
var count = db.movie_stats.countDocuments();
print("Total imported documents: " + count);

// 2. Query execution plan BEFORE index (COLLSCAN)
print("\n--- [1] Query Plan BEFORE creating index (COLLSCAN) ---");
var expBefore = db.movie_stats.find({ movie_id: 1 }).explain("executionStats");
printjson({
    stage: expBefore.executionStats.executionStages.stage,
    nReturned: expBefore.executionStats.nReturned,
    totalDocsExamined: expBefore.executionStats.totalDocsExamined,
    executionTimeMillis: expBefore.executionStats.executionTimeMillis
});

// 3. Create ascending index on movie_id
print("\n--- [2] Creating B-Tree Index on movie_id ---");
var idxResult = db.movie_stats.createIndex({ movie_id: 1 });
print("Index created: " + idxResult);

// 4. Query execution plan AFTER index (IXSCAN)
print("\n--- [3] Query Plan AFTER creating index (IXSCAN) ---");
var expAfter = db.movie_stats.find({ movie_id: 1 }).explain("executionStats");
printjson({
    stage: expAfter.executionStats.executionStages.stage,
    inputStage: expAfter.executionStats.executionStages.inputStage ? expAfter.executionStats.executionStages.inputStage.stage : "N/A",
    nReturned: expAfter.executionStats.nReturned,
    totalDocsExamined: expAfter.executionStats.totalDocsExamined,
    executionTimeMillis: expAfter.executionStats.executionTimeMillis
});
print("=================================================");
