from django.db import models
from django.conf import settings


class Group(models.Model):
    name = models.CharField("Nome", max_length=200)
    description = models.TextField()

    class Meta:
        verbose_name = "Grupo"
        verbose_name_plural = "Grupos"
        ordering = ["name"]

    def __str__(self):
        return self.name


class System(models.Model):
    title = models.CharField("Titulo", max_length=200)
    description = models.TextField()
    group = models.ForeignKey(
        Group, on_delete=models.PROTECT, related_name="systems", verbose_name="Sistema"
    )
    created_at = models.DateTimeField("Data de cadastro", auto_now_add=True)
    updated_at = models.DateTimeField(
        "Última atualização",
        auto_now=True,
    )

    class Meta:
        verbose_name = "Sistema"
        verbose_name_plural = "Sistemas"
        ordering = ["title"]

    def __str__(self):
        return self.title


class Demands(models.Model):
    class Priority(models.TextChoices):
        HIGH = "high", "Alta"
        MEDIUM = "medium", "Media"
        LOW = "low", "Baixa"

    class Status(models.TextChoices):
        PENDING = "pending", "Pendente"
        IN_PROGRESS = "in_progress", "Em andamento"
        COMPLETED = "completed", "Finalizado"

    system = models.ForeignKey(
        System, on_delete=models.PROTECT, related_name="demands", verbose_name="Sistema"
    )
    title = models.CharField("Titulo", max_length=200)
    description = models.TextField()
    requester = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="requester_demands",
        verbose_name="Solicitante",
    )
    developer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="developer_demands",
        verbose_name="Desenvolvedor",
        null=True,
        blank=True,
    )
    priority = models.CharField(
        "Prioridade",
        max_length=10,
        choices=Priority.choices,
        default=Priority.LOW,
    )
    status = models.CharField(
        "Status",
        max_length=15,
        choices=Status.choices,
        default=Status.PENDING,
    )
    created_at = models.DateTimeField("Data de cadastro", auto_now_add=True)
    updated_at = models.DateTimeField(
        "Última atualização",
        auto_now=True,
    )

    class Meta:
        verbose_name = "Demanda"
        verbose_name_plural = "Demandas"
        ordering = ["title"]

    def __str__(self):
        return self.title


class Topic(models.Model):
    demanda = models.ForeignKey(
        Demands, on_delete=models.CASCADE, related_name="topics", verbose_name="Demanda"
    )
    title = models.CharField("Titulo", max_length=200)
    description = models.TextField()

    business_rule = models.TextField()
    criterion_accept = models.TextField()

    created_at = models.DateTimeField("Data de cadastro", auto_now_add=True)
    updated_at = models.DateTimeField(
        "Última atualização",
        auto_now=True,
    )

    class Meta:
        verbose_name = "Topico"
        verbose_name_plural = "Topicos"
        ordering = ["title"]

    def __str__(self):
        return self.title


# TODO: implementar
class Version_Rule(models.Model):
    pass
