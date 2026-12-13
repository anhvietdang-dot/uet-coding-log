def sum_scores_by_course(records):
  d = {}
  for i in records:
    course = i[0]
    score = i[1]
    if course in d:
      d[course] += score
    else:
      d[course] = score
   return d