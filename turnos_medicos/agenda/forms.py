from django import forms
from .models import Turno, Medico

class TurnoForm(forms.ModelForm):
    class Meta:
        model = Turno
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Al inicio no mostrar médicos
        self.fields['medico'].queryset = Medico.objects.none()

        if 'especialidad' in self.data:
            try:
                especialidad_id = int(self.data.get('especialidad'))
                self.fields['medico'].queryset = Medico.objects.filter(
                    especialidad_id=especialidad_id
                )
            except (ValueError, TypeError):
                pass
        elif self.instance.pk:
            self.fields['medico'].queryset = self.instance.especialidad.medico_set.all()