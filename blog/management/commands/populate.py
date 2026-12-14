
import random

from datetime import datetime

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone

from blog.models import Post


class Command(BaseCommand):
    help = 'Cria trabalhos fictícios para testes da Manni Artes'

    def handle(self, *args, **kwargs):

        User = get_user_model()
        users = list(User.objects.all())

        if not users:
            self.stdout.write(
                self.style.ERROR(
                    'Nenhum usuário encontrado. Crie um superusuário primeiro.'
                )
            )
            return

        if Post.all_objects.exists():
            self.stdout.write(
                self.style.WARNING(
                    'Já existem publicações cadastradas. Nenhum registro foi criado.'
                )
            )
            return

        trabalhos = [
            {
                'title': 'Bastidor Floral',
                'summary': 'Bordado artesanal com delicados detalhes florais.',
                'textbody': 'Uma peça artesanal com flores bordadas à mão, ideal para decorar ambientes e presentear pessoas especiais.'
            },
            {
                'title': 'Bordado Personalizado',
                'summary': 'Uma peça feita especialmente para você.',
                'textbody': 'Bordados personalizados produzidos com carinho e atenção aos detalhes, tornando cada peça única.'
            },
            {
                'title': 'Borboletas Bordadas',
                'summary': 'Detalhes delicados inspirados na natureza.',
                'textbody': 'Um trabalho artesanal inspirado na beleza das borboletas, com cores e detalhes cuidadosamente bordados.'
            },
            {
                'title': 'Decoração em Bastidor',
                'summary': 'Arte em bordado para deixar seu ambiente especial.',
                'textbody': 'Bastidor decorativo feito à mão, perfeito para compor ambientes aconchegantes e cheios de personalidade.'
            },
            {
                'title': 'Presente Artesanal',
                'summary': 'Uma lembrança especial feita à mão.',
                'textbody': 'Peça artesanal criada para transformar momentos especiais em lembranças únicas.'
            },
        ]

        agora = timezone.now()

        for trabalho in trabalhos:
            Post.all_objects.create(
                user=random.choice(users),
                title=trabalho['title'],
                summary=trabalho['summary'],
                created_at=agora,
                thumbnail='https://picsum.photos/800/600',
                textbody=trabalho['textbody'],
                views=0,
                is_active=True,
                is_deleted=False
            )

        self.stdout.write(
            self.style.SUCCESS(
                f'{len(trabalhos)} trabalhos fictícios cadastrados com sucesso!'
            )
        )
