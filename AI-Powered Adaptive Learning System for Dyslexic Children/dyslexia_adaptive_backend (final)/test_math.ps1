# test_math.ps1 - Complete Math Test Script

Write-Host "🧮 MATH MODULE TEST" -ForegroundColor Green
Write-Host "=================="

# Create user
$user = Invoke-RestMethod -Uri "http://localhost:5001/api/users" -Method Post -ContentType "application/json" -Body '{"name": "PowerShell Test", "age": 12}'
$userId = $user.user.id
Write-Host "✅ User Created: ID $userId"

# Start math session
$startBody = @{user_id = $userId} | ConvertTo-Json
$session = Invoke-RestMethod -Uri "http://localhost:5001/api/math/start" -Method Post -ContentType "application/json" -Body $startBody
Write-Host "✅ Math Session Started"

# Get question
$questionBody = @{user_id = $userId} | ConvertTo-Json
$question = Invoke-RestMethod -Uri "http://localhost:5001/api/math/question" -Method Post -ContentType "application/json" -Body $questionBody
Write-Host "📝 Question: $($question.question.question)"
Write-Host "🔢 Expected: $($question.question.answer)"

# Test multiple answer formats
$testAnswers = @($question.question.answer, "0", "0.0", "5", "5.0")

foreach ($testAnswer in $testAnswers) {
    $submitBody = @{
        user_id = $userId
        answer = $testAnswer
        response_time = 3
    } | ConvertTo-Json
    
    $result = Invoke-RestMethod -Uri "http://localhost:5001/api/math/submit" -Method Post -ContentType "application/json" -Body $submitBody
    
    $status = if ($result.is_correct) { "✅ CORRECT" } else { "❌ WRONG" }
    Write-Host "   Answer '$testAnswer': $status"
}

Write-Host "`n🎉 Test Complete!" -ForegroundColor Green