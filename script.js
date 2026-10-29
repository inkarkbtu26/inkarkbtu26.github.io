const content = document.querySelector("#content");
const status = document.querySelector("#loading-status");
const backToTopButton = document.querySelector("#back-to-top");

function updateBackToTopVisibility() {
    backToTopButton.hidden = window.scrollY <= 300;
}

window.addEventListener("scroll", updateBackToTopVisibility, { passive: true });
backToTopButton.addEventListener("click", () => {
    window.scrollTo({
        top: 0,
        behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"
    });
});

async function loadProtectedAreas() {
    try {
        const response = await fetch("data.json");
        if (!response.ok) {
            throw new Error(`Не удалось загрузить data.json: ${response.status}`);
        }

        const data = await response.json();
        if (!Array.isArray(data.sections)) {
            throw new Error("В data.json отсутствует список разделов.");
        }

        for (const sectionData of data.sections) {
            const section = document.createElement("section");

            const heading = document.createElement("h2");
            const headingText = document.createElement("i");
            headingText.textContent = sectionData.title;
            heading.append(headingText);
            section.append(heading);

            const description = document.createElement("p");
            const term = document.createElement("b");
            term.textContent = sectionData.term;
            description.append(term, ` — ${sectionData.description}`);
            section.append(description);

            const listHeading = document.createElement("h3");
            listHeading.textContent = sectionData.listTitle;
            section.append(listHeading);

            const list = document.createElement("ul");
            for (const item of sectionData.items) {
                const listItem = document.createElement("li");
                listItem.textContent = item;
                list.append(listItem);
            }
            section.append(list);

            const sourceLink = document.createElement("a");
            sourceLink.href = sectionData.source.url;
            sourceLink.textContent = sectionData.source.label;
            section.append(sourceLink);

            const image = document.createElement("img");
            image.src = sectionData.image.src;
            image.alt = sectionData.image.alt;
            image.width = 300;
            section.append(image);

            const caption = document.createElement("p");
            const captionText = document.createElement("b");
            captionText.textContent = sectionData.image.caption;
            caption.append(captionText);
            section.append(caption);

            content.append(section);
        }

        status.remove();
    } catch (error) {
        console.error("Ошибка загрузки данных страницы:", error);
        status.textContent = "Не удалось загрузить данные страницы. Проверьте, что сайт запущен через веб-сервер.";
    }
}

loadProtectedAreas();
