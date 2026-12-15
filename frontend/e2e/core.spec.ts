import {test,expect} from "@playwright/test";
test("landing page introduces SkillGraph",async({page})=>{await page.goto("/");await expect(page.getByText(/Don't just claim skills/i)).toBeVisible();await expect(page.getByText("SkillGraph").first()).toBeVisible();});
test("sign in page renders",async({page})=>{await page.goto("/auth");await expect(page.getByRole("heading",{name:/welcome back/i})).toBeVisible();});
test("dashboard route renders",async({page})=>{await page.goto("/dashboard");await expect(page.getByRole("heading",{name:"Overview"})).toBeVisible();});
