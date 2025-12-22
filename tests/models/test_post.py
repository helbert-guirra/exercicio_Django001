import pytest
from blog.factories import PostFactory


@pytest.fixture
def post_published():
    return PostFactory(title='pytest with factory', status=1)


@pytest.fixture
def post_draft():
    return PostFactory(title='draft post', status=0)


@pytest.mark.django_db
def test_create_published_post(post_published):
    assert post_published.title == 'pytest with factory'
    assert post_published.status == 1


@pytest.mark.django_db
def test_create_draft_post(post_draft):
    assert post_draft.title == 'draft post'
    assert post_draft.status == 0


@pytest.mark.django_db
def test_post_has_author(post_published):
    assert post_published.author is not None
    assert post_published.author.username is not None


@pytest.mark.django_db
def test_post_str_method(post_published):
    assert str(post_published) == post_published.title


@pytest.mark.django_db
def test_post_slug_is_unique():
    post1 = PostFactory(slug='unique-slug')
    assert post1.slug == 'unique-slug'