from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Course, Enrollment, Question, Choice, Submission


@login_required
def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    user = request.user
    enrollment = Enrollment.objects.get(user=user, course=course)

    submission = Submission.objects.create(enrollment=enrollment)
    selected_choice_ids = request.POST.getlist('choice')
    for choice_id in selected_choice_ids:
        choice = get_object_or_404(Choice, pk=int(choice_id))
        submission.choices.add(choice)
    submission.save()

    return redirect('onlinecourse:show_exam_result', course_id=course.id, submission_id=submission.id)


@login_required
def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)
    selected_choice_ids = list(submission.choices.values_list('id', flat=True))

    total_score = 0
    possible_score = 0
    for question in course.question_set.all():
        possible_score += question.grade
        if question.is_get_score(selected_choice_ids):
            total_score += question.grade

    score = int((total_score / possible_score) * 100) if possible_score > 0 else 0

    context = {
        'course': course,
        'submission': submission,
        'selected_ids': selected_choice_ids,
        'grade': score,
    }
    return render(request, 'onlinecourse/exam_result_bootstrap.html', context)
