---
title: "SMTP Basic Auth Shutoff: What Small Offices Should Do"
slug: microsoft-365-smtp-basic-auth-shutoff-2027
date: 2026-12-30
description: "Microsoft will turn off SMTP basic authentication in Exchange Online starting late January 2027. Learn how to keep scanner and app email working."
sources:
---
# SMTP Basic Auth Shutoff: What Small Offices Should Do

By FIX256 Team
Last reviewed: December 30, 2026

Toward the end of January 2027, Microsoft will gradually start turning off basic authentication for SMTP AUTH in Exchange Online by default. Scanners, copiers, and apps that send email through Microsoft 365 with only a mailbox username and password will stop sending once the change reaches your office. Find those devices now and move them to OAuth or another supported sending method [[1]](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078).

## What is changing, and when

SMTP AUTH is the method many devices and business apps use to send email through a Microsoft 365 mailbox. Basic authentication means the device signs in with a saved username and password. OAuth, which Microsoft calls modern authentication, uses access tokens instead [[3]](https://learn.microsoft.com/en-us/exchange/client-developer/legacy-protocols/how-to-authenticate-an-imap-pop-smtp-application-by-using-oauth). Microsoft is retiring basic authentication because the older method is more exposed to credential theft, phishing, and password guessing [[2]](https://techcommunity.microsoft.com/blog/exchange/exchange-online-to-retire-basic-auth-for-client-submission-smtp-auth/4114750).

This is a slow rollout, so it won't hit every Microsoft 365 organization on the same day [[1]](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078). Older Microsoft announcements give different dates, including deadlines in 2026. The December 16, 2026 reminder is the latest guidance and sets the start for late January 2027 [[1]](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078) [[2]](https://techcommunity.microsoft.com/blog/exchange/exchange-online-to-retire-basic-auth-for-client-submission-smtp-auth/4114750).

If you run a small law office, a CPA or tax firm, or another business in Goshen or elsewhere in the Hudson Valley, this could affect how scanned client documents, appointment reminders, and automated notices leave your office. Tax offices in particular should deal with it before filing season gets busy.

## How to find out what's affected

In the Exchange admin center, open the **SMTP AUTH Clients Submission** report. Microsoft says this report lists the mailboxes that applications, devices, and workflows still use with basic authentication [[1]](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078).

Then match each mailbox on that list to a real device or program. For each one, write down:

- what it sends and who receives it, especially whether anything goes to clients outside your office;
- who supports it, such as your copier dealer, software vendor, or IT provider;
- whether the vendor supports OAuth with Exchange Online.

## How to keep your scanner and apps sending email

**Switch to OAuth.** This is Microsoft's preferred fix wherever possible [[1]](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078). Ask the device maker or software vendor whether an update or a setting change adds OAuth support. With OAuth, the application is registered with Microsoft Entra and signs in using an access token [[3]](https://learn.microsoft.com/en-us/exchange/client-developer/legacy-protocols/how-to-authenticate-an-imap-pop-smtp-application-by-using-oauth). If the current scanner or app can't do this, replace it with one that supports OAuth [[2]](https://techcommunity.microsoft.com/blog/exchange/exchange-online-to-retire-basic-auth-for-client-submission-smtp-auth/4114750).

**Use SMTP relay with a connector.** Microsoft 365 can accept email from your device through an inbound connector. The connector recognizes your device by a TLS certificate, which Microsoft recommends, or by a static public IP address. This method can send to people inside and outside your office, but it can't be used by a service hosted by a third party. Microsoft lists it for cases where its other options don't work for you [[4]](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/how-to-set-up-a-multifunction-device-or-application-to-send-email-using-microsoft-365-or-office-365).

**Use a different sending service.** High Volume Email for Microsoft 365 is for messages sent to people inside your own organization. For messages to both internal and external recipients, Microsoft points to Azure Communication Services Email [[4]](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/how-to-set-up-a-multifunction-device-or-application-to-send-email-using-microsoft-365-or-office-365) [[2]](https://techcommunity.microsoft.com/blog/exchange/exchange-online-to-retire-basic-auth-for-client-submission-smtp-auth/4114750). Before you send client documents through any other service, check who can access them there.

**Use an email server in your office.** If you already run your own email server, Microsoft also describes sending through that server, either with authentication or with a restricted relay [[4]](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/how-to-set-up-a-multifunction-device-or-application-to-send-email-using-microsoft-365-or-office-365).

Whichever option you choose, send a test message from every device after the change and confirm that it arrives. Microsoft recommends testing all of your mail sending before the rollout reaches you [[1]](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078).

## If you need a temporary exemption

An administrator with the Global Admin or Exchange Admin role can open Microsoft's self-service diagnostic at https://aka.ms/SMTPBasicAuthDiag. Enter up to 10 mailboxes at a time. You can exempt up to 50 mailboxes in total, which lets them keep using basic authentication until March 31, 2027. The same diagnostic shows your current exemptions [[1]](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078).

Only this diagnostic grants the exemption. Changing Exchange settings such as `SmtpClientAuthenticationDisabled` does not exempt a mailbox [[1]](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078).

Don't wait to see whether your mail stops. Microsoft says this is a planned change, and customers whose messages are blocked won't be able to raise an urgent escalation [[1]](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078).

## Frequently asked questions

### Will my office scanner stop emailing scans in 2027?

It will if the scanner sends through Exchange Online SMTP AUTH with a saved Microsoft 365 username and password. Check the scanner's email settings and the SMTP AUTH Clients Submission report. If it already uses OAuth, the scanner can keep sending that way [[1]](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078) [[3]](https://learn.microsoft.com/en-us/exchange/client-developer/legacy-protocols/how-to-authenticate-an-imap-pop-smtp-application-by-using-oauth).

### When will Microsoft turn off SMTP AUTH basic authentication?

The gradual rollout begins toward the end of January 2027. Microsoft says the change won't be applied to all organizations at once [[1]](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078).

### How do I request the SMTP basic auth exemption before March 2027?

Have a Global Admin or Exchange Admin run the diagnostic at https://aka.ms/SMTPBasicAuthDiag and enter the mailboxes that need more time. Exemptions cover up to 50 mailboxes and last until March 31, 2027 [[1]](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078).

### What happens to exempted mailboxes after March 31, 2027?

Microsoft says the current exemptions last until that date. Its timeline page says Microsoft will announce the final removal date in the second half of 2027 [[5]](https://techcommunity.microsoft.com/blog/exchange/updated-exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835). In replies to readers, a Microsoft representative said Microsoft will share further updates before March 31 [[1]](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078). Plan to move every device before the exemptions end.

### Why did my office scanner stop sending email through Microsoft 365?

One possible cause is this change. Microsoft's original announcement says clients still using basic authentication for SMTP client submission will receive the error "550 5.7.30 Basic authentication is not supported for Client Submission" once that method is permanently disabled [[2]](https://techcommunity.microsoft.com/blog/exchange/exchange-online-to-retire-basic-auth-for-client-submission-smtp-auth/4114750).

## Related guides

- [Still Using Text Codes for Microsoft 365? Test a Replacement Before February](https://www.fix256.com/blog/microsoft-365-text-message-mfa-retirement-small-offices)
- [Microsoft 365 Baseline Security Mode: Test the Work Before You Turn It On](https://www.fix256.com/blog/microsoft-365-baseline-security-mode-small-office-rollout)
- [CISA's October Advisory Offers a Practical Cloud-Email Check for Small Offices](https://www.fix256.com/blog/cisa-october-advisory-cloud-email-small-offices)
- [Microsoft 365 Business Premium for law firms](https://www.fix256.com/microsoft-365-business-premium-law-firms)

## Sources

1. Microsoft Exchange Team, [Reminder: SMTP AUTH Basic Authentication Will Be Disabled by Default Soon](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078), December 16, 2026
2. Microsoft Exchange Team, [Exchange Online to retire Basic auth for Client Submission (SMTP AUTH)](https://techcommunity.microsoft.com/blog/exchange/exchange-online-to-retire-basic-auth-for-client-submission-smtp-auth/4114750)
3. Microsoft Learn, [Authenticate an IMAP, POP or SMTP connection using OAuth](https://learn.microsoft.com/en-us/exchange/client-developer/legacy-protocols/how-to-authenticate-an-imap-pop-smtp-application-by-using-oauth)
4. Microsoft Learn, [How to set up a multifunction device or application to send email using Microsoft 365 or Office 365](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/how-to-set-up-a-multifunction-device-or-application-to-send-email-using-microsoft-365-or-office-365)
5. Microsoft Exchange Team, [Exchange Online SMTP AUTH Basic Authentication Deprecation Timeline](https://techcommunity.microsoft.com/blog/exchange/updated-exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835), updated December 24, 2026

Book a free 20-minute call: https://calendar.app.google/jJf25UeTNo1npcAT9
