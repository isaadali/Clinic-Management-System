from django.shortcuts import render,redirect,get_object_or_404
from .forms import MedicineForm
from .models import Medicine
from django.db.models import Q
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required
def Medicine_list(request):
    query = request.GET.get('q','')

    if query:
        medicines = Medicine.objects.filter(
            Q(name__icontains=query)
        )
    else:
        medicines = Medicine.objects.all()

    return render(
        request,
        'medicines/medicine_list.html',
        {
            'medicines': medicines,
            'query': query
        }
    )


@login_required
def Medicine_create(request):
    if request.method == 'POST':
        form = MedicineForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('medicine_list')
    else:
        form = MedicineForm()

    return render(
        request,
        'medicines/medicine_form.html',
        {'form': form}
    )


@login_required
def Medicine_update(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)

    if request.method == 'POST':
        form = MedicineForm(request.POST, instance=medicine)

        if form.is_valid():
            form.save()
            return redirect('medicine_list')
    else:
        form = MedicineForm(instance=medicine)

    return render(
        request,
        'medicines/medicine_form.html',
        {'form': form}
    )

@login_required
def Medicine_delete(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)

    if request.method == 'POST':
        medicine.delete()
        return redirect('medicine_list')

    return render(
        request,
        'medicines/medicine_confirm_delete.html',
        {'medicine': medicine}
    )