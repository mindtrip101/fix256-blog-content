---
title: "Passkeys for a Small Office: Replace Text Code MFA in Time"
slug: passkeys-small-office-microsoft-text-mfa
date: 2026-12-30
description: "Microsoft is ending its text and voice MFA for most work accounts in February 2027. Follow this simple plan to move your small office to passkeys."
sources:
---
# Passkeys for a Small Office: Replace Text Code MFA in Time

By FIX256 Team

Last reviewed: December 30, 2026

Starting February 1, 2027, Microsoft will stop providing text message and voice call multifactor authentication (MFA) for most work accounts, so small offices in Goshen and the Hudson Valley should move staff to passkeys beforehand. Global Administrators and external users follow on July 1, 2027. Law offices, CPA and tax firms, and other small businesses can get ready by listing affected accounts, setting up two sign-in methods for each person, and testing them on the devices people use. [1](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement)

## What is Microsoft changing?

The change applies to Microsoft Entra ID, the sign-in service behind Microsoft 365 work accounts. On September 1, 2026, passkeys became the default authentication experience, and Microsoft began automatically enabling them for users who were enabled for SMS or voice. [1](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement)

A passkey is a sign-in credential stored on a device or in a credential manager that syncs across devices. Microsoft describes passkeys as resistant to phishing, SIM-swap, and replay attacks. Staff who already use passkeys, Windows Hello for Business, or another phishing-resistant method can keep using them. [1](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement)

For a first test, see our December guide to [testing a replacement for text code MFA](https://www.fix256.com/blog/microsoft-365-text-message-mfa-retirement-small-offices).

## A simple rollout plan

### 1. List who still uses text codes

Microsoft provides a PowerShell script that finds everyone enabled for SMS or voice, and the person running it needs the Global Reader, Authentication Policy Administrator, or Security Reader role. [1](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement)

If your Microsoft Entra license is P1 or P2, the Authentication Methods Activity report also helps. It is under Entra ID > Authentication methods > Activity, with separate Registration and Usage tabs. Registration shows which methods people have set up, and Usage shows which methods they actually use to sign in and reset passwords. [2](https://learn.microsoft.com/en-us/entra/identity/authentication/howto-authentication-methods-activity)

Include part-time and seasonal staff, guest accounts, and the accounts used at your front desk. Note which phones and computers each person signs in from.

### 2. Set up passkeys, starting with a small group

Start with a few people who use different devices. Microsoft recommends a pilot group that includes more than just administrators. [3](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-deploy-phishing-resistant-passwordless-authentication)

Your administrator chooses which passkeys are allowed in the Authentication methods policy. Passkeys in Microsoft Authenticator require an admin to enable Passkey (FIDO2), and they work on phones running Android 14 and later or iOS 17 and later. [4](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-enable-authenticator-passkey) For someone who can't use a phone, a FIDO2 security key is another option. [1](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement)

Before expanding to everyone, tell staff what is changing and when, and give them instructions for their type of device. [1](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement)

### 3. Prompt the rest of the office and track progress

A registration campaign prompts people to set up a passkey or Microsoft Authenticator after they complete MFA. Your administrator can find it under Entra ID > Authentication methods > Registration campaign and choose which users or groups to include. [5](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-mfa-registration-campaign)

Don't rely on the prompts alone. By default, users can snooze the passkey prompt as many times as they want. [1](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement) Check your list and help anyone who hasn't finished. Installing Microsoft Authenticator isn't enough by itself; the person has to complete registration. [6](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement-experience)

### 4. Keep a backup method

Microsoft recommends that each user register at least two authentication methods, in case the primary device is lost or stolen. One example is a passkey plus Windows Hello for Business on the person's workstation. [3](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-deploy-phishing-resistant-passwordless-authentication)

Test sign-in from every computer and phone the person needs. A passkey stored only on one device may not be available when someone signs in from another. [6](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement-experience) Don't count a text message as the backup, because the retirement also covers text and voice for self-service password reset. [7](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement-faq)

### 5. Handle shared and front-desk accounts

If your front desk checks an info@ address by signing in to one shared account, consider an Exchange shared mailbox. Microsoft lists reception and front-desk mailboxes as uses for these. Give individual users permission, and block direct sign-in to the shared mailbox account, as Microsoft advises. [8](https://learn.microsoft.com/en-us/microsoft-365/admin/email/about-shared-mailboxes)

For a front-desk computer that several people use, have each person sign in as themselves. Microsoft says Windows Hello for Business should only be used when each person on a PC signs in as themselves, not on a kiosk with a shared user account. Security keys are an option for shared devices. [3](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-deploy-phishing-resistant-passwordless-authentication)

### 6. Remember admins

Don't wait until July for administrators. Microsoft typically recommends starting with administrators. It recommends FIDO2 security keys for them, or a passkey in Microsoft Authenticator. [3](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-deploy-phishing-resistant-passwordless-authentication)

Also check any emergency access accounts. Microsoft recommends keeping two or more of these accounts in case normal administrative access fails, and protecting them with a strong method that differs from the one used by normal admin accounts. [9](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access)

## Frequently asked questions

### Is Microsoft getting rid of text message codes?

Microsoft is retiring the SMS and voice authentication that it provides itself. An organization with a business, regulatory, or operational need to keep these methods can contract with a telephony provider through Microsoft Security Store. [1](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement)

### What happens if my staff still use text codes in February?

Users whose only available MFA method is SMS or voice will be required to register a passkey before they can finish signing in. They can't skip this prompt. [1](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement) If your sign-in policies restrict which methods are allowed, ask your IT person to check that those policies allow passkeys. [6](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement-experience)

### Can a small office postpone Microsoft's SMS MFA retirement?

There is a temporary option to opt out of automatic passkey enablement, but it doesn't postpone the retirement. Microsoft says there is no opt out from enforcement. [1](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement)

### Do guests and outside users have the same deadline?

Not always. External users follow July 1, 2027, but internal guest users follow February 1, 2027. [1](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement)

## Related guides

- [Still Using Text Codes for Microsoft 365? Test a Replacement Before February](https://www.fix256.com/blog/microsoft-365-text-message-mfa-retirement-small-offices)
- [Microsoft 365 Baseline Security Mode: Test the Work Before You Turn It On](https://www.fix256.com/blog/microsoft-365-baseline-security-mode-small-office-rollout)
- [How Small Law and CPA Offices Can Reduce Email Fraud](https://www.fix256.com/blog/business-email-compromise-prevention-small-office)
- [FIX256 IT services, including email and access planning](https://www.fix256.com/#services)

## Sources

1. Microsoft Learn, [Passkeys by default and retirement of Microsoft-provided SMS and voice authentication](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement)
2. Microsoft Learn, [Authentication Methods Activity](https://learn.microsoft.com/en-us/entra/identity/authentication/howto-authentication-methods-activity)
3. Microsoft Learn, [Plan a phishing-resistant passwordless authentication deployment in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-deploy-phishing-resistant-passwordless-authentication)
4. Microsoft Learn, [Enable passkeys in Authenticator](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-enable-authenticator-passkey)
5. Microsoft Learn, [Run a registration campaign to set up a passkey or Microsoft Authenticator](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-mfa-registration-campaign)
6. Microsoft Learn, [What happens when Microsoft-provided SMS and voice retire](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement-experience)
7. Microsoft Learn, [Frequently asked questions about SMS and voice retirement](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement-faq)
8. Microsoft Learn, [About shared mailboxes in Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/admin/email/about-shared-mailboxes)
9. Microsoft Learn, [Manage emergency access accounts in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access)

Book a free 20-minute call: https://calendar.app.google/jJf25UeTNo1npcAT9
